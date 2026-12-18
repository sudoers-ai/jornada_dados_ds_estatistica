# -*- coding: utf-8 -*-
"""
Chamado p2: "o teste deu p = 0,08, entao o e-mail novo nao funciona".

Rode:
    make rodar f=chamados/p2.py
"""
import os

import numpy as np
import pandas as pd
from scipy import stats

from liga.cenarios import problema, entregar

df = pd.read_csv(os.path.join(problema("p2"), "envios.csv"))
tab = df.groupby("grupo")["abriu"].agg(["sum", "count"])
a, b = tab.loc["A"], tab.loc["B"]
tabela = np.array([[a["sum"], a["count"] - a["sum"]], [b["sum"], b["count"] - b["sum"]]])
p = float(stats.chi2_contingency(tabela, correction=False).pvalue)
print("abertura: A = %.1f%%  B = %.1f%%  (p = %.3f)"
      % (100 * a["sum"] / a["count"], 100 * b["sum"] / b["count"], p))

# conclusao ingenua: p > 0,05, logo nao funciona. Mas o teste tinha poder para ver 6 pontos?
entregar("p2", sem_efeito=True, poder=0.0, n_necessario=250)
