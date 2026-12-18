# -*- coding: utf-8 -*-
"""
Chamado j2: "a campanha A converteu mais, troca tudo pra A!".

Rode:
    make rodar f=chamados/j2.py
"""
import os

import pandas as pd

from liga.cenarios import problema, entregar

df = pd.read_csv(os.path.join(problema("j2"), "campanhas.csv"))
taxas = df.groupby("grupo")["converteu"].mean()
print("conversao: A = %.1f%%  |  B = %.1f%%" % (100 * taxas["A"], 100 * taxas["B"]))

# conclusao ingenua: A converteu mais, logo A vence. E a amostra? E o acaso?
entregar("j2", a_vence=True, p_valor=0.0)
