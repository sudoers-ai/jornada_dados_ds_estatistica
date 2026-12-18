# -*- coding: utf-8 -*-
"""s1: paradoxo de Simpson - o cupom foi dado mais aos estados que convertem pouco,
o que inverte o total; ajustando por estado, o cupom ajuda."""
import datetime
import os
import shutil

import pandas as pd

from liga.cenarios import problema, entrega

# por estado: (sem cupom: visitas, conversoes), (com cupom: visitas, conversoes)
# ALTO converte muito e quase nao recebeu cupom; BAIXO converte pouco e recebeu quase todo.
# Em cada estado o cupom soma +10 pp, mas o total inverte.
ESTADOS = {
    "ALTO":  {0: (800, 480), 1: (100, 70)},    # 60%% -> 70%%
    "BAIXO": {0: (100, 20),  1: (800, 240)},   # 20%% -> 30%%
}


def _ler():
    return pd.read_csv(os.path.join(problema("s1"), "pedidos.csv"))


def _efeitos(df):
    bruto = float(df[df.recebeu_cupom == 1].converteu.mean() - df[df.recebeu_cupom == 0].converteu.mean())
    partes, pesos = [], []
    for uf, g in df.groupby("estado"):
        com = g[g.recebeu_cupom == 1].converteu
        sem = g[g.recebeu_cupom == 0].converteu
        if len(com) and len(sem):
            partes.append((com.mean() - sem.mean()) * len(g))
            pesos.append(len(g))
    ajustado = float(sum(partes) / sum(pesos))
    return bruto, ajustado


def abrir():
    pasta = problema("s1")
    os.makedirs(pasta, exist_ok=True)
    linhas = []
    for uf, grupos in ESTADOS.items():
        for cupom, (visitas, conv) in grupos.items():
            linhas += [(uf, cupom, 1)] * conv + [(uf, cupom, 0)] * (visitas - conv)
    df = pd.DataFrame(linhas, columns=["estado", "recebeu_cupom", "converteu"])
    df = df.sample(frac=1, random_state=404).reset_index(drop=True)
    df.to_csv(os.path.join(pasta, "pedidos.csv"), index=False)


def desfazer():
    shutil.rmtree(problema("s1"), ignore_errors=True)


def conferir(aberto_em):
    e = entrega("s1")
    if not e:
        return [(False, "falta rodar o seu arquivo: make rodar f=chamados/s1.py")]
    if datetime.datetime.fromisoformat(e["quando"]) < aberto_em:
        return [(False, "a conclusao foi gravada antes de abrir o chamado; rode o arquivo de novo")]
    df = _ler()
    bruto, ajustado = _efeitos(df)
    r = []
    if not bool(e.get("ajuda")):
        r.append((False, "voce concluiu que o cupom atrapalha; ajustando por estado ele ajuda "
                         "(+%.1f pp) - o total negativo e o paradoxo de Simpson" % (100 * ajustado)))
    else:
        r.append((True, "voce concluiu que o cupom AJUDA, ajustando pelo estado (confundidor)"))
    eb = e.get("efeito_bruto")
    if eb is None or abs(float(eb) - bruto) > 0.02:
        r.append((False, "grave efeito_bruto correto (%.3f: o total, negativo)" % bruto))
    elif float(eb) >= 0:
        r.append((False, "o efeito_bruto deveria ser negativo (o total engana): deu %.3f" % float(eb)))
    else:
        r.append((True, "efeito bruto %.1f pp (negativo, enganoso)" % (100 * bruto)))
    ea = e.get("efeito_ajustado")
    if ea is None or abs(float(ea) - ajustado) > 0.02:
        r.append((False, "grave efeito_ajustado correto (%.3f: media por estado, ponderada)" % ajustado))
    elif float(ea) <= 0:
        r.append((False, "o efeito_ajustado deveria ser positivo (o cupom ajuda em cada estado)"))
    else:
        r.append((True, "efeito ajustado +%.1f pp: por estado o cupom ajuda" % (100 * ajustado)))
    return r
