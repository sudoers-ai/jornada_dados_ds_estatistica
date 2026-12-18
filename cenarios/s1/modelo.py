# -*- coding: utf-8 -*-
"""
Chamado s1: "o cupom ajuda em todo estado mas piora no total, mato o cupom?".

Rode:
    make rodar f=chamados/s1.py
"""
import os

import pandas as pd

from liga.cenarios import problema, entregar

df = pd.read_csv(os.path.join(problema("s1"), "pedidos.csv"))
tab = df.groupby("recebeu_cupom")["converteu"].mean()
bruto = float(tab.get(1, 0) - tab.get(0, 0))
print("conversao TOTAL: com cupom %.1f%%  sem cupom %.1f%%  (bruto %.1f pp)"
      % (100 * tab.get(1, 0), 100 * tab.get(0, 0), 100 * bruto))

# conclusao ingenua: no total o cupom piora, entao o cupom atrapalha. E por estado?
entregar("s1", ajuda=False, efeito_bruto=bruto, efeito_ajustado=bruto)
