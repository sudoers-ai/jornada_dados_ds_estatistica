# -*- coding: utf-8 -*-
"""
Testa a conferencia com conclusoes montadas na mao: o que ela tem de aceitar e o
que tem de recusar. Grava numa pasta temporaria, sem tocar nas suas conclusoes.

    python tests/testar_conferencia.py        (dentro do container)
"""
import contextlib
import importlib
import io
import json
import os
import shutil
import sys
import tempfile
import types

import nbformat
import numpy as np
import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.etapas import ETAPAS, notebook     # noqa: E402

cf = importlib.import_module("liga.conferir")        # "from liga import conferir" traz a funcao
respostas = importlib.import_module("liga.respostas")
REF = cf.referencia()


@contextlib.contextmanager
def pasta():
    tmp, antes = tempfile.mkdtemp(), respostas.ARQUIVO
    respostas.ARQUIVO = os.path.join(tmp, "respostas.json")
    try:
        yield
    finally:
        respostas.ARQUIVO = antes
        shutil.rmtree(tmp, ignore_errors=True)


def mudo(fn, *a, **k):
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        fn(*a, **k)
    return saida.getvalue()


def concluida(n):
    """As conclusoes certas como a versao anterior do curso gravava (sem os campos novos)."""
    d = {}
    for chave, item in REF[str(n)]["itens"].items():
        if item.get("novo"):
            continue
        d[chave] = item["limites"] if item["tipo"] == "ic_contem" and "limites" in item else item["valor"]
        if item["tipo"] == "ic_contem" and "limites" not in item:
            d[chave] = [item["valor"] - 1.8, item["valor"] + 1.6]
    return d


def passa(n, **troca):
    with pasta():
        mudo(respostas.responder, n, **dict(concluida(n), **troca))
        return cf.conferiu(n)


def celula(n, trecho):
    nb = nbformat.read(os.path.join(RAIZ, notebook(n)), as_version=4)
    return next(c.source for c in nb.cells if c.cell_type == "code" and trecho in c.source)


def test_quem_concluiu_pela_versao_anterior_continua_concluido():
    for n, _, _ in ETAPAS:
        assert passa(n), n


def test_etapa_1_pede_2000_amostras():
    assert passa(1, n_amostras=2000) and passa(1, n_amostras=5000)
    assert not passa(1, n_amostras=100)


def test_etapa_4_confere_o_p_valor():
    p = REF["4"]["itens"].get("p_valor", {}).get("valor", 5.6e-6)
    assert passa(4, p_valor=p) and passa(4, p_valor=np.float64(p))
    for errado in (0, 0.0, 1.0, p / 2):
        assert not passa(4, p_valor=errado), errado


def test_etapa_7_confere_os_limites_e_o_true_ou_false():
    lo, hi = REF["7"]["itens"]["efeito_ic"].get("limites", (0.333, 3.7925))
    assert passa(7, efeito_ic=[lo + 0.05, hi - 0.05], tratamento_melhor=np.bool_(True))
    assert not passa(7, efeito_ic=[2.0, 2.3]), "intervalo estreito inventado"
    assert not passa(7, efeito_ic=[0.0, 3.9]), "limites inventados"
    for falso in ("não", "False", 1):
        assert not passa(7, tratamento_melhor=falso), falso


def test_o_que_falta_aparece_sem_entregar_a_conclusao():
    for n, _, _ in ETAPAS:
        for chave, item in REF[str(n)]["itens"].items():
            if item["tipo"] == "flag":
                assert item["texto"].startswith("se "), item["texto"]
        if n in (8, 9):
            assert not any("(" in i["texto"] for i in REF[str(n)]["itens"].values()), n
        with pasta():
            mudo(respostas.responder, n, **dict(list(concluida(n).items())[:1]))
            texto = mudo(cf.conferir, n)
            for chave in list(concluida(n))[1:]:       # o nome da variavel tambem pode contar a conclusao
                assert "_" not in chave or chave not in texto, chave


def test_valor_que_nao_vira_json_nao_apaga_o_que_ja_esta_gravado():
    with pasta():
        mudo(respostas.responder, 1, media_populacao=1.0)
        for ruim in (object(), {1, 2}):
            assert "Nada gravado" in mudo(respostas.responder, 2, vies=ruim, media_base=2.0)
            assert respostas.resposta(1) == {"media_populacao": 1.0} and respostas.resposta(2) == {}
        mudo(respostas.responder, 2, vies=np.int64(3), media_base=np.array([1.5])[0])
        assert respostas.resposta(2) == {"vies": 3, "media_base": 1.5}


def test_etapa_5_arredonda_o_n_para_cima():
    ns = {"n": 174.2, "simulacoes": types.SimpleNamespace(poder_simulado=lambda d, n: 0.8)}
    exec("import math\n" + celula(5, "poder_simulado("), ns)
    assert ns["n"] == 175


def test_etapa_6_aceita_premium_como_categoria():
    codigo = celula(6, "coeficientes = {}")
    for indice in (["Intercept", "qtd_itens", "peso_kg", "premium"],
                   ["Intercept", "C(premium)[T.1]", "qtd_itens", "peso_kg"],
                   ["Intercept", "qtd_itens"]):
        ns = {"modelo": types.SimpleNamespace(params=pd.Series(1.0, index=indice), rsquared=0.5)}
        mudo(exec, codigo, ns)
        assert ("coef_premium" in ns["coeficientes"]) == (len(indice) == 4), indice


def test_com_solucao_exige_a_solucao():
    with open(os.path.join(RAIZ, "Makefile"), encoding="utf-8") as fh:
        texto = fh.read()
    assert "testar-com-solucao: tem-solucao " in texto and "trilha/liga/gabarito.py" in texto


if __name__ == "__main__":
    falhas = 0
    for nome, teste in sorted(globals().items()):
        if not nome.startswith("test_"):
            continue
        try:
            teste()
            print("✅ %s" % nome)
        except Exception as e:      # noqa: BLE001
            falhas += 1
            print("❌ %s: %s: %s" % (nome, type(e).__name__, str(e).splitlines()[0] if str(e) else ""))
    raise SystemExit(1 if falhas else 0)
