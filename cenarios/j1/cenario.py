# -*- coding: utf-8 -*-
"""j1: a media subiu, mas foi so um punhado de pedidos gigantes - a mediana nao mudou."""
import datetime
import os
import shutil

import numpy as np
import pandas as pd

from liga.cenarios import problema, entrega


def _ler():
    pasta = problema("j1")
    base = pd.read_csv(os.path.join(pasta, "base.csv"))
    semana = pd.read_csv(os.path.join(pasta, "semana.csv"))
    return base, semana


def abrir():
    pasta = problema("j1")
    os.makedirs(pasta, exist_ok=True)
    rng = np.random.default_rng(101)
    base = rng.lognormal(5.3, 0.55, 800)
    semana = rng.lognormal(5.3, 0.55, 300)
    # quatro pedidos gigantes de um cliente corporativo novo: inflam a media, nao a mediana
    semana = np.concatenate([semana, [48000.0, 52000.0, 61000.0, 45000.0]])
    pd.DataFrame({"valor": np.round(base, 2)}).to_csv(os.path.join(pasta, "base.csv"), index=False)
    pd.DataFrame({"valor": np.round(semana, 2)}).to_csv(os.path.join(pasta, "semana.csv"), index=False)


def desfazer():
    shutil.rmtree(problema("j1"), ignore_errors=True)


def conferir(aberto_em):
    e = entrega("j1")
    if not e:
        return [(False, "falta rodar o seu arquivo: make rodar f=chamados/j1.py "
                        "(ele grava a conclusao com entregar())")]
    if datetime.datetime.fromisoformat(e["quando"]) < aberto_em:
        return [(False, "a conclusao foi gravada antes de abrir o chamado; rode o arquivo de novo")]
    _, semana = _ler()
    mediana_real = float(semana["valor"].median())
    r = []
    if bool(e.get("subiu_de_verdade")):
        r.append((False, "voce concluiu que o ticket subiu de verdade; a mediana nao mudou - "
                         "foram poucos pedidos gigantes puxando a media"))
    else:
        r.append((True, "voce concluiu que NAO houve alta real do ticket tipico"))
    m = e.get("mediana_semana")
    if m is None:
        r.append((False, "grave tambem a mediana_semana que voce calculou (prova de que olhou os dados)"))
    elif abs(float(m) - mediana_real) > max(5.0, 0.02 * mediana_real):
        r.append((False, "a mediana_semana que voce gravou (%.2f) nao bate com os dados (%.2f)"
                         % (float(m), mediana_real)))
    else:
        r.append((True, "mediana da semana R$ %.2f, igual a dos meses anteriores" % mediana_real))
    return r
