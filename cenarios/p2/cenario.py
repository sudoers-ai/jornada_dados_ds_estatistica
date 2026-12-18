# -*- coding: utf-8 -*-
"""p2: efeito real de 6 pontos (20%->26%), mas 250 por grupo da pouco poder;
o teste nao significativo (p~0,08) nao prova ausencia de efeito."""
import datetime
import os
import shutil

import numpy as np
import pandas as pd
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

from liga.cenarios import problema, entrega

BASE = 0.20          # abertura do e-mail atual
RELEVANTE = 0.26     # efeito que o time considera relevante: +6 pontos


def _ler():
    return pd.read_csv(os.path.join(problema("p2"), "envios.csv"))


def _poder_e_n(n_por_grupo):
    h = proportion_effectsize(RELEVANTE, BASE)
    pot = NormalIndPower()
    poder = float(pot.power(h, nobs1=n_por_grupo, alpha=0.05, ratio=1.0, alternative="two-sided"))
    n_nec = float(pot.solve_power(h, power=0.80, alpha=0.05, ratio=1.0, alternative="two-sided"))
    return poder, n_nec


def abrir():
    pasta = problema("p2")
    os.makedirs(pasta, exist_ok=True)
    rng = np.random.default_rng(12)
    a = rng.binomial(1, BASE, 250)       # atual: 20%
    b = rng.binomial(1, RELEVANTE, 250)  # novo: 26% de verdade
    linhas = [("A", int(x)) for x in a] + [("B", int(x)) for x in b]
    df = pd.DataFrame(linhas, columns=["grupo", "abriu"]).sample(frac=1, random_state=12).reset_index(drop=True)
    df.to_csv(os.path.join(pasta, "envios.csv"), index=False)


def desfazer():
    shutil.rmtree(problema("p2"), ignore_errors=True)


def conferir(aberto_em):
    e = entrega("p2")
    if not e:
        return [(False, "falta rodar o seu arquivo: make rodar f=chamados/p2.py")]
    if datetime.datetime.fromisoformat(e["quando"]) < aberto_em:
        return [(False, "a conclusao foi gravada antes de abrir o chamado; rode o arquivo de novo")]
    df = _ler()
    n = int(df.groupby("grupo")["abriu"].count().min())
    poder, n_nec = _poder_e_n(n)
    r = []
    if bool(e.get("sem_efeito")):
        r.append((False, "voce concluiu que o e-mail nao funciona; o teste tinha pouco poder "
                         "(%.0f%%) - nao dar significativo nao prova ausencia de efeito" % (100 * poder)))
    else:
        r.append((True, "voce concluiu que o resultado e INCONCLUSIVO, nao que nao ha efeito"))
    pd_ = e.get("poder")
    if pd_ is None:
        r.append((False, "grave o poder do teste para o efeito relevante (20%% -> 26%%) com %d por grupo" % n))
    elif abs(float(pd_) - poder) > 0.08:
        r.append((False, "o poder que voce gravou (%.2f) nao bate com o calculado (%.2f)" % (float(pd_), poder)))
    elif float(pd_) >= 0.80:
        r.append((False, "esse poder (%.2f) ja seria alto; com %d por grupo o poder e so %.2f" % (float(pd_), n, poder)))
    else:
        r.append((True, "poder de apenas %.0f%% para ver 6 pontos com %d por grupo" % (100 * poder, n)))
    nn = e.get("n_necessario")
    if nn is None:
        r.append((False, "grave n_necessario: quantos envios por grupo para 80%% de poder"))
    elif abs(float(nn) - n_nec) > 0.25 * n_nec:
        r.append((False, "n_necessario (%s) nao bate: para 80%% de poder seriam ~%.0f por grupo" % (nn, n_nec)))
    else:
        r.append((True, "para 80%% de poder seriam ~%.0f por grupo (voce tem %d)" % (n_nec, n)))
    return r
