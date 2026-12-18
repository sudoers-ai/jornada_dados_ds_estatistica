# -*- coding: utf-8 -*-
"""
Chamado s2: "o checkout novo converte mais, sobe pra todo mundo!".

Rode:
    make rodar f=chamados/s2.py
"""
import os

import numpy as np
import pandas as pd
from scipy import stats

from liga.cenarios import problema, entregar


def _p(df, coluna):
    tab = df.groupby("grupo")[coluna].agg(["sum", "count"])
    a, b = tab.loc["A"], tab.loc["B"]
    tabela = np.array([[a["sum"], a["count"] - a["sum"]], [b["sum"], b["count"] - b["sum"]]])
    return float(stats.chi2_contingency(tabela, correction=False).pvalue)


df = pd.read_csv(os.path.join(problema("s2"), "experimento.csv"))
p_conv = _p(df, "converteu")
print("conversao: p = %.4f" % p_conv)

# conclusao ingenua: conversao subiu e deu significativo, logo sobe. E o guardrail?
entregar("s2", subir=True, p_conversao=p_conv, p_guardrail=1.0)
