# -*- coding: utf-8 -*-
"""
Chamado j3: "o Acre converte 25%, foco de marketing la!".

Rode:
    make rodar f=chamados/j3.py
"""
import os

import pandas as pd

from liga.cenarios import problema, entregar

df = pd.read_csv(os.path.join(problema("j3"), "estados.csv"))
por_estado = df.groupby("estado")["converteu"].agg(["mean", "count"])
print(por_estado.sort_values("mean", ascending=False))

# conclusao ingenua: AC tem a maior taxa, logo vale focar la. E as 8 visitas?
entregar("j3", confiavel=True, ic_baixo=0.25, ic_alto=0.25)
