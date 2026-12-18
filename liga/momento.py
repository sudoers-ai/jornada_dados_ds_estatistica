# -*- coding: utf-8 -*-
"""
O momento da Liga: o nucleo canonico que esta disciplina le.

Na unificacao, o nucleo (pessoas e pedidos da Liga) deixou de ser gerado aqui a
cada carga e passou a vir de um MOMENTO congelado e versionado (ex.
v1-padrao-2026-09): a mesma foto da loja que todos os cursos usam. O momento e
CSV por tabela (pedidos, itens_pedidos, pessoas, produtos, categorias), no
esquema do gerador canonico, mais o MOMENTO.json com as versoes e os sha256.

De onde o momento e lido, na ordem:
  1. a pasta apontada por LIGA_MOMENTO_DIR;
  2. /momento/<MOMENTO>/          (volume entregue pelo servico liga-dados);
  3. /opt/liga/momentos/<MOMENTO>/ (embutido na imagem da familia);
  4. dados/momento/<MOMENTO>/     (copia local).
Se nenhuma existir, o nucleo e regenerado pelo gerador canonico embutido
(gerador/liga_sudoers_gen.py), com a MESMA semente: os bytes do nucleo sao os
mesmos do momento. Assim o repositorio continua rodando sozinho sem o volume.

O momento e so leitura: a disciplina nunca altera uma linha dele. O que e
proprio da disciplina (os efeitos plantados) fica em
gerador/extensao_estatistica.py.
"""
from __future__ import annotations

import csv
import os

MOMENTO = os.environ.get("LIGA_MOMENTO", "v1-padrao-2026-09")
SEMENTE = 42

# Colunas das tabelas do momento (os CSV nao tem cabecalho; ver MOMENTO.json).
_COLS = {
    "pedidos": ["id", "id_pessoa", "dt_venda", "valor_total"],
    "itens_pedidos": ["id_pedido", "id_produto", "qtde", "valor_total"],
    "pessoas": ["id", "nome", "sexo", "dt_nasc"],
    "produtos": ["id", "id_categoria", "descricao", "valor_unit"],
    "categorias": ["id", "descricao"],
}


class Nucleo:
    """O nucleo canonico lido do momento: as pessoas e os pedidos da Liga."""

    def __init__(self, pessoas, pedidos, momento=MOMENTO):
        self.pessoas = pessoas
        self.pedidos = pedidos
        self.momento = momento


def _candidatos():
    env = os.environ.get("LIGA_MOMENTO_DIR")
    if env:
        yield env
    yield os.path.join("/momento", MOMENTO)
    yield os.path.join("/opt/liga/momentos", MOMENTO)
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    yield os.path.join(raiz, "dados", "momento", MOMENTO)


def diretorio():
    """A primeira pasta de momento com pedidos.csv e pessoas.csv; ou None."""
    for d in _candidatos():
        if os.path.exists(os.path.join(d, "pedidos.csv")) and \
           os.path.exists(os.path.join(d, "pessoas.csv")):
            return d
    return None


def _ler_csv(d, tabela):
    cols = _COLS[tabela]
    with open(os.path.join(d, tabela + ".csv"), encoding="utf-8", newline="") as fh:
        return [dict(zip(cols, linha)) for linha in csv.reader(fh)]


def _do_momento(d):
    cat = {int(c["id"]): c["descricao"] for c in _ler_csv(d, "categorias")}
    prod_cat = {int(p["id"]): int(p["id_categoria"]) for p in _ler_csv(d, "produtos")}
    itens_por_pedido = {}
    for it in _ler_csv(d, "itens_pedidos"):
        itens_por_pedido.setdefault(int(it["id_pedido"]), []).append({
            "categoria": cat[prod_cat[int(it["id_produto"])]],
            "qtde": int(it["qtde"]),
            "valor_total": float(it["valor_total"]),
        })
    pedidos = []
    for p in _ler_csv(d, "pedidos"):
        pid = int(p["id"])
        pedidos.append({
            "id": pid,
            "id_pessoa": int(p["id_pessoa"]),
            "valor_total": float(p["valor_total"]),
            "itens": itens_por_pedido[pid],
        })
    pessoas = [{"id": int(p["id"])} for p in _ler_csv(d, "pessoas")]
    return Nucleo(pessoas, pedidos)


def _regenerado():
    # Sem volume do momento: regenera do gerador canonico (nucleo identico).
    from gerador.liga_sudoers_gen import gerar_universo
    u = gerar_universo(semente=SEMENTE)
    return Nucleo(u.pessoas, u.pedidos)


def carregar():
    """O nucleo do momento. Le os CSV congelados; na falta, regenera igual."""
    d = diretorio()
    return _do_momento(d) if d is not None else _regenerado()
