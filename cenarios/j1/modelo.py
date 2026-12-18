# -*- coding: utf-8 -*-
"""
Chamado j1: "o ticket medio subiu!".

Rode:
    make rodar f=chamados/j1.py
"""
import os

import pandas as pd

from liga.cenarios import problema, entregar

pasta = problema("j1")
base = pd.read_csv(os.path.join(pasta, "base.csv"))
semana = pd.read_csv(os.path.join(pasta, "semana.csv"))

media_base = base["valor"].mean()
media_semana = semana["valor"].mean()
print("ticket MEDIO: meses anteriores R$ %.2f  ->  esta semana R$ %.2f" % (media_base, media_semana))

# conclusao ingenua: a media subiu, entao o ticket subiu. Sera?
entregar("j1", subiu_de_verdade=True, mediana_semana=float(semana["valor"].median()))
