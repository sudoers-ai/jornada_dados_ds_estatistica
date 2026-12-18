# -*- coding: utf-8 -*-
"""s2: a metrica primaria (conversao) sobe e e significativa, mas o guardrail
(reclamacoes) tambem piora de forma significativa - nao se sobe assim."""
import datetime
import os
import shutil

import numpy as np
import pandas as pd
from scipy import stats

from liga.cenarios import problema, entrega

# contagens fixas por grupo (1000 visitas cada)
CONTAS = {
    "A": {"n": 1000, "converteu": 120, "reclamou": 50},   # 12%% conversao, 5%% reclamacoes
    "B": {"n": 1000, "converteu": 160, "reclamou": 90},   # 16%% conversao, 9%% reclamacoes
}


def _ler():
    return pd.read_csv(os.path.join(problema("s2"), "experimento.csv"))


def _p(df, coluna):
    tab = df.groupby("grupo")[coluna].agg(["sum", "count"])
    a, b = tab.loc["A"], tab.loc["B"]
    tabela = np.array([[a["sum"], a["count"] - a["sum"]], [b["sum"], b["count"] - b["sum"]]])
    return float(stats.chi2_contingency(tabela, correction=False).pvalue)


def _taxa(df, grupo, coluna):
    return float(df[df["grupo"] == grupo][coluna].mean())


def abrir():
    pasta = problema("s2")
    os.makedirs(pasta, exist_ok=True)
    rng = np.random.default_rng(505)
    linhas = []
    for grupo, c in CONTAS.items():
        conv = [1] * c["converteu"] + [0] * (c["n"] - c["converteu"])
        recl = [1] * c["reclamou"] + [0] * (c["n"] - c["reclamou"])
        rng.shuffle(recl)   # reclamacao independe de ter convertido
        linhas += [(grupo, conv[i], recl[i]) for i in range(c["n"])]
    df = pd.DataFrame(linhas, columns=["grupo", "converteu", "reclamou"])
    df = df.sample(frac=1, random_state=505).reset_index(drop=True)
    df.to_csv(os.path.join(pasta, "experimento.csv"), index=False)


def desfazer():
    shutil.rmtree(problema("s2"), ignore_errors=True)


def conferir(aberto_em):
    e = entrega("s2")
    if not e:
        return [(False, "falta rodar o seu arquivo: make rodar f=chamados/s2.py")]
    if datetime.datetime.fromisoformat(e["quando"]) < aberto_em:
        return [(False, "a conclusao foi gravada antes de abrir o chamado; rode o arquivo de novo")]
    df = _ler()
    p_conv = _p(df, "converteu")
    p_guard = _p(df, "reclamou")
    conv_sobe = _taxa(df, "B", "converteu") > _taxa(df, "A", "converteu")
    guard_pior = _taxa(df, "B", "reclamou") > _taxa(df, "A", "reclamou")
    r = []
    if bool(e.get("subir")):
        r.append((False, "voce concluiu que sobe; a metrica de protecao (reclamacoes) piorou "
                         "de forma significativa (p = %.4f) - guardrail estourado, nao sobe" % p_guard))
    else:
        r.append((True, "voce concluiu que NAO sobe: o guardrail estourou"))
    pc = e.get("p_conversao")
    if pc is None or abs(float(pc) - p_conv) > 0.01:
        r.append((False, "grave p_conversao correto (%.4f)" % p_conv))
    elif not (conv_sobe and p_conv < 0.05):
        r.append((False, "a conversao do B deveria subir e dar significativa"))
    else:
        r.append((True, "conversao sobe e e significativa (p = %.4f)" % p_conv))
    pg = e.get("p_guardrail")
    if pg is None or abs(float(pg) - p_guard) > 0.01:
        r.append((False, "grave p_guardrail: o teste na metrica de protecao (reclamou), que da %.4f" % p_guard))
    elif not guard_pior:
        r.append((False, "no B as reclamacoes nao caem; confira a direcao do guardrail"))
    elif p_guard >= 0.05:
        r.append((False, "esse p_guardrail (%.4f) nao seria significativo; refaca o teste em reclamou" % p_guard))
    else:
        r.append((True, "o guardrail (reclamacoes) piorou e e significativo (p = %.4f)" % p_guard))
    return r
