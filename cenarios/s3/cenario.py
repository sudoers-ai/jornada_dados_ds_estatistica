# -*- coding: utf-8 -*-
"""s3: A e B tem a MESMA taxa (sem efeito); espiar todo dia e parar quando cruza
0,05 infla o falso positivo. No dado completo (14 dias) nao ha diferenca."""
import datetime
import os
import shutil

import numpy as np
import pandas as pd
from scipy import stats

from liga.cenarios import problema, entrega

DIAS = 14
POR_DIA = 100   # por grupo, por dia
TAXA = 0.10     # igual para A e B: nao ha vencedor de verdade


def _ler():
    return pd.read_csv(os.path.join(problema("s3"), "visitas.csv"))


def _p(df, correction=False):
    tab = df.groupby("grupo")["converteu"].agg(["sum", "count"])
    if set(tab.index) != {"A", "B"}:
        return 1.0
    a, b = tab.loc["A"], tab.loc["B"]
    tabela = np.array([[a["sum"], a["count"] - a["sum"]], [b["sum"], b["count"] - b["sum"]]])
    return float(stats.chi2_contingency(tabela, correction=correction).pvalue)


def abrir():
    pasta = problema("s3")
    os.makedirs(pasta, exist_ok=True)
    rng = np.random.default_rng(55)
    a = rng.binomial(1, TAXA, DIAS * POR_DIA)
    b = rng.binomial(1, TAXA, DIAS * POR_DIA)
    dia = np.arange(DIAS * POR_DIA) // POR_DIA + 1
    linhas = ([("A", int(a[i]), int(dia[i])) for i in range(len(a))]
              + [("B", int(b[i]), int(dia[i])) for i in range(len(b))])
    df = pd.DataFrame(linhas, columns=["grupo", "converteu", "dia"])
    df.to_csv(os.path.join(pasta, "visitas.csv"), index=False)


def desfazer():
    shutil.rmtree(problema("s3"), ignore_errors=True)


def conferir(aberto_em):
    e = entrega("s3")
    if not e:
        return [(False, "falta rodar o seu arquivo: make rodar f=chamados/s3.py")]
    if datetime.datetime.fromisoformat(e["quando"]) < aberto_em:
        return [(False, "a conclusao foi gravada antes de abrir o chamado; rode o arquivo de novo")]
    df = _ler()
    p_final = _p(df)                         # qui-quadrado sem correcao
    p_final_yates = _p(df, correction=True)  # com correcao de Yates: os dois sao aceitos
    r = []
    if bool(e.get("vencedor_real")):
        r.append((False, "voce concluiu que o B venceu; no dado completo nao ha diferenca "
                         "(p = %.2f) - o significativo veio de espiar antes da hora" % p_final))
    else:
        r.append((True, "voce concluiu que NAO ha vencedor real: foi artefato de parar cedo"))
    pf = e.get("p_final")
    if pf is None or min(abs(float(pf) - p_final), abs(float(pf) - p_final_yates)) > 0.02:
        r.append((False, "grave p_final: o teste com TODOS os 14 dias, que da %.3f" % p_final))
    elif float(pf) <= 0.05:
        r.append((False, "o p_final deveria passar de 0,05 (sem diferenca no completo): veja se usou os 14 dias"))
    else:
        r.append((True, "no teste completo (14 dias) p = %.2f: sem diferenca" % p_final))
    d = e.get("dia_parada")
    pp = e.get("p_na_parada")
    if d is None or pp is None:
        r.append((False, "grave dia_parada e p_na_parada: o dia em que ele parou e o p de la"))
    else:
        p_no_dia = _p(df[df["dia"] <= int(d)])
        if abs(float(pp) - p_no_dia) > 0.02:
            r.append((False, "o p_na_parada (%s) nao bate com o teste ate o dia %s (%.3f)" % (pp, d, p_no_dia)))
        elif p_no_dia >= 0.05:
            r.append((False, "ate o dia %s o p nao era < 0,05; de que dia veio a 'vitoria'?" % d))
        else:
            r.append((True, "ate o dia %s dava p = %.3f (< 0,05): foi aqui que ele parou" % (d, p_no_dia)))
    return r
