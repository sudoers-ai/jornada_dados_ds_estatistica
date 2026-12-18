# -*- coding: utf-8 -*-
"""j2: 12,5% x 10% com amostra pequena nao e diferenca - o IC abraca o zero."""
import datetime
import os
import shutil

import numpy as np
import pandas as pd
from scipy import stats

from liga.cenarios import problema, entrega


def _ler():
    return pd.read_csv(os.path.join(problema("j2"), "campanhas.csv"))


def _p_valor(df):
    """p-valor de referencia (qui-quadrado sem correcao)."""
    return _ps_validos(df)["sem correcao"]


def _ps_validos(df):
    """Tres metodos validos para comparar duas proporcoes, todos aceitos no conferir:
    qui-quadrado sem correcao, qui-quadrado com correcao de Yates e o exato de Fisher."""
    tab = df.groupby("grupo")["converteu"].agg(["sum", "count"])
    a, b = tab.loc["A"], tab.loc["B"]
    tabela = np.array([[a["sum"], a["count"] - a["sum"]], [b["sum"], b["count"] - b["sum"]]])
    return {
        "sem correcao": float(stats.chi2_contingency(tabela, correction=False).pvalue),
        "Yates": float(stats.chi2_contingency(tabela, correction=True).pvalue),
        "Fisher": float(stats.fisher_exact(tabela)[1]),
    }


def abrir():
    pasta = problema("j2")
    os.makedirs(pasta, exist_ok=True)
    # contagens fixas: A 15/120 (12,5%), B 11/110 (10,0%). Sem diferenca de verdade.
    linhas = ([("A", 1)] * 15 + [("A", 0)] * 105 + [("B", 1)] * 11 + [("B", 0)] * 99)
    df = pd.DataFrame(linhas, columns=["grupo", "converteu"])
    df = df.sample(frac=1, random_state=202).reset_index(drop=True)
    df.to_csv(os.path.join(pasta, "campanhas.csv"), index=False)


def desfazer():
    shutil.rmtree(problema("j2"), ignore_errors=True)


def conferir(aberto_em):
    e = entrega("j2")
    if not e:
        return [(False, "falta rodar o seu arquivo: make rodar f=chamados/j2.py")]
    if datetime.datetime.fromisoformat(e["quando"]) < aberto_em:
        return [(False, "a conclusao foi gravada antes de abrir o chamado; rode o arquivo de novo")]
    df = _ler()
    ps = _ps_validos(df)
    p = ps["sem correcao"]
    r = []
    if bool(e.get("a_vence")):
        r.append((False, "voce concluiu que A vence; com essa amostra a diferenca nao e significativa (p = %.2f)" % p))
    else:
        r.append((True, "voce concluiu que a diferenca NAO e significativa: inconclusivo"))
    pv = e.get("p_valor")
    if pv is None:
        r.append((False, "grave tambem o p_valor que voce calculou"))
    elif min(abs(float(pv) - pm) for pm in ps.values()) > 0.05:
        r.append((False, "o p_valor que voce gravou (%.3f) nao bate com o teste (%.3f)" % (float(pv), p)))
    elif float(pv) <= 0.05:
        r.append((False, "um p_valor <= 0,05 diria que ha diferenca; refaca o teste nas duas proporcoes"))
    else:
        r.append((True, "teste de proporcoes: p = %.2f (> 0,05), a diferenca cabe no acaso" % p))
    return r
