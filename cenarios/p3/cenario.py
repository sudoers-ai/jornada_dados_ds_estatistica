# -*- coding: utf-8 -*-
"""p3: quem responde a pesquisa e mais satisfeito que a base - vies de nao resposta
faz a pesquisa superestimar a satisfacao real."""
import datetime
import os
import shutil

import numpy as np
import pandas as pd

from liga.cenarios import problema, entrega


def _ler():
    return pd.read_csv(os.path.join(problema("p3"), "clientes.csv"))


def abrir():
    pasta = problema("p3")
    os.makedirs(pasta, exist_ok=True)
    rng = np.random.default_rng(1)
    n = 1500
    satisfacao = np.clip(rng.normal(6.0, 2.2, n), 0, 10)
    # quanto mais satisfeito, mais responde (vies de nao resposta)
    prob = 1.0 / (1.0 + np.exp(-(satisfacao - 6.5) * 0.9))
    respondeu = (rng.random(n) < prob).astype(int)
    pd.DataFrame({"satisfacao": np.round(satisfacao, 2), "respondeu": respondeu}) \
        .to_csv(os.path.join(pasta, "clientes.csv"), index=False)


def desfazer():
    shutil.rmtree(problema("p3"), ignore_errors=True)


def conferir(aberto_em):
    e = entrega("p3")
    if not e:
        return [(False, "falta rodar o seu arquivo: make rodar f=chamados/p3.py")]
    if datetime.datetime.fromisoformat(e["quando"]) < aberto_em:
        return [(False, "a conclusao foi gravada antes de abrir o chamado; rode o arquivo de novo")]
    df = _ler()
    m_resp = float(df[df["respondeu"] == 1]["satisfacao"].mean())
    m_base = float(df["satisfacao"].mean())
    r = []
    if bool(e.get("representa_todos")):
        r.append((False, "voce concluiu que a pesquisa representa a base; quem respondeu e mais "
                         "satisfeito (%.2f) que a base inteira (%.2f): vies de nao resposta" % (m_resp, m_base)))
    else:
        r.append((True, "voce concluiu que a pesquisa NAO representa a base: ha vies de nao resposta"))
    mr = e.get("media_respondentes")
    if mr is None or abs(float(mr) - m_resp) > 0.1:
        r.append((False, "grave media_respondentes correta (%.2f)" % m_resp))
    else:
        r.append((True, "media dos respondentes %.2f" % m_resp))
    mb = e.get("media_base")
    if mb is None:
        r.append((False, "grave media_base: a media de satisfacao de TODOS os clientes"))
    elif abs(float(mb) - m_resp) < 0.1:
        r.append((False, "a media_base que voce gravou e a dos respondentes; use TODOS os clientes"))
    elif abs(float(mb) - m_base) > 0.1:
        r.append((False, "a media_base (%s) nao bate com a base inteira (%.2f)" % (mb, m_base)))
    else:
        r.append((True, "a base inteira tem media %.2f, bem abaixo dos %.2f da pesquisa" % (m_base, m_resp)))
    return r
