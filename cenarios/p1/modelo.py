# -*- coding: utf-8 -*-
"""
Chamado p1: "uma de vinte metricas deu positivo, o app novo melhora ela!".

Rode:
    make rodar f=chamados/p1.py
"""
import os

import pandas as pd
from scipy import stats

from liga.cenarios import problema, entregar

df = pd.read_csv(os.path.join(problema("p1"), "metricas.csv"))
metricas = [c for c in df.columns if c != "grupo"]
a = df[df["grupo"] == "A"]
b = df[df["grupo"] == "B"]

p = stats.ttest_ind(a["cliques_no_rodape"], b["cliques_no_rodape"]).pvalue
print("cliques_no_rodape: p = %.3f" % p)

# conclusao ingenua: deu p < 0,05, logo o app novo melhora essa metrica.
# Mas foram 20 metricas testadas de uma vez. Quantos falsos positivos se espera?
entregar("p1", achado_real=True, n_significativos=1, n_apos_correcao=1)
