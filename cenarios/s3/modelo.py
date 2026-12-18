# -*- coding: utf-8 -*-
"""
Chamado s3: "parei no 4o dia com p = 0,01, o B venceu!".

Rode:
    make rodar f=chamados/s3.py
"""
import os

import numpy as np
import pandas as pd
from scipy import stats

from liga.cenarios import problema, entregar


def _p(df):
    tab = df.groupby("grupo")["converteu"].agg(["sum", "count"])
    a, b = tab.loc["A"], tab.loc["B"]
    tabela = np.array([[a["sum"], a["count"] - a["sum"]], [b["sum"], b["count"] - b["sum"]]])
    return float(stats.chi2_contingency(tabela, correction=False).pvalue)


df = pd.read_csv(os.path.join(problema("s3"), "visitas.csv"))
ate_dia4 = df[df["dia"] <= 4]
p4 = _p(ate_dia4)
print("ate o dia 4: p = %.3f  (parei aqui e declarei o B vencedor)" % p4)

# conclusao ingenua: deu significativo no dia 4, logo B venceu. E o teste completo?
entregar("s3", vencedor_real=True, p_final=p4, dia_parada=4, p_na_parada=p4)
