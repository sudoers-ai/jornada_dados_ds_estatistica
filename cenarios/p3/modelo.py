# -*- coding: utf-8 -*-
"""
Chamado p3: "a pesquisa deu 7,4, os clientes estao satisfeitos".

Rode:
    make rodar f=chamados/p3.py
"""
import os

import pandas as pd

from liga.cenarios import problema, entregar

df = pd.read_csv(os.path.join(problema("p3"), "clientes.csv"))
media_respondentes = df[df["respondeu"] == 1]["satisfacao"].mean()
print("satisfacao media dos respondentes: %.2f" % media_respondentes)

# conclusao ingenua: a pesquisa representa a base. E quem nao respondeu?
entregar("p3", representa_todos=True, media_respondentes=float(media_respondentes),
         media_base=float(media_respondentes))
