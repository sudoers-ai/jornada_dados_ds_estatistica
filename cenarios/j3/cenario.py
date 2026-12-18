# -*- coding: utf-8 -*-
"""j3: 25% de conversao num estado com 8 visitas nao e confiavel - o IC e enorme."""
import datetime
import os
import shutil

import numpy as np
import pandas as pd

from liga.cenarios import problema, entrega


def _ler():
    return pd.read_csv(os.path.join(problema("j3"), "estados.csv"))


def abrir():
    pasta = problema("j3")
    os.makedirs(pasta, exist_ok=True)
    linhas = []
    # estados grandes, conversao ~ 12%
    grandes = {"SP": (400, 48), "MG": (300, 36), "RJ": (260, 31), "BA": (150, 17)}
    for uf, (n, conv) in grandes.items():
        linhas += [(uf, 1)] * conv + [(uf, 0)] * (n - conv)
    # AC: minusculo, 2 de 8 (25%) por acaso
    linhas += [("AC", 1)] * 2 + [("AC", 0)] * 6
    df = pd.DataFrame(linhas, columns=["estado", "converteu"]).sample(frac=1, random_state=303).reset_index(drop=True)
    df.to_csv(os.path.join(pasta, "estados.csv"), index=False)


def desfazer():
    shutil.rmtree(problema("j3"), ignore_errors=True)


def conferir(aberto_em):
    e = entrega("j3")
    if not e:
        return [(False, "falta rodar o seu arquivo: make rodar f=chamados/j3.py")]
    if datetime.datetime.fromisoformat(e["quando"]) < aberto_em:
        return [(False, "a conclusao foi gravada antes de abrir o chamado; rode o arquivo de novo")]
    df = _ler()
    geral = float(df["converteu"].mean())
    r = []
    if bool(e.get("confiavel")):
        r.append((False, "voce concluiu que os 25% do AC sao confiaveis; sao so 8 visitas - "
                         "o intervalo de confianca e enorme"))
    else:
        r.append((True, "voce concluiu que os 25%% do AC NAO sao confiaveis (amostra minuscula)"))
    lo, hi = e.get("ic_baixo"), e.get("ic_alto")
    if lo is None or hi is None:
        r.append((False, "grave o intervalo de confianca da taxa do AC: ic_baixo e ic_alto"))
    else:
        lo, hi = float(lo), float(hi)
        if hi - lo < 0.15:
            r.append((False, "o seu intervalo [%.2f; %.2f] e estreito demais para 8 visitas" % (lo, hi)))
        elif not (lo <= geral <= hi):
            r.append((False, "o intervalo do AC deveria conter a taxa geral (%.1f%%): com 8 visitas nao da "
                             "para dizer que o AC e diferente" % (100 * geral)))
        else:
            r.append((True, "IC do AC [%.0f%%; %.0f%%] abraca a taxa geral (%.0f%%): nada de especial"
                            % (100 * lo, 100 * hi, 100 * geral)))
    return r
