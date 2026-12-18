# -*- coding: utf-8 -*-
"""
A analise do teste A/B: o grupo novo converte mais, ou foi sorte?

Reaproveita o desenho da analise A/B do jornada_dados_mlops: o intervalo de
confianca vem do BOOTSTRAP sorteando CLIENTES (nao visitas) com reposicao,
porque foi o cliente que o sorteio do experimento mandou para cada grupo -
as visitas de um mesmo cliente andam juntas.
"""
from __future__ import annotations

import numpy as np
from scipy import stats


def conversao_por_cliente(df, metrica="converteu"):
    """Agrega por (grupo, cliente): soma da metrica e numero de visitas."""
    g = df.assign(_sucesso=df[metrica], _visitas=1).groupby(["grupo", "id_cliente"])
    return g[["_sucesso", "_visitas"]].sum()


def _taxa(parte, indices):
    s = parte["_sucesso"].to_numpy()[indices]
    v = parte["_visitas"].to_numpy()[indices]
    return 100 * s.sum() / v.sum()


def diferenca_com_ic(df, metrica="converteu", n=4000, semente=0, conf=0.95):
    """Diferenca de conversao (por 100 visitas) entre tratamento e controle,
    com intervalo de confianca por bootstrap de CLIENTES. Devolve
    (diferenca_observada, ic_baixo, ic_alto)."""
    rng = np.random.default_rng(semente)
    por = conversao_por_cliente(df, metrica)
    camp, trat = por.loc["controle"], por.loc["tratamento"]
    obs = _taxa(trat, np.arange(len(trat))) - _taxa(camp, np.arange(len(camp)))
    difs = [_taxa(trat, rng.integers(0, len(trat), len(trat)))
            - _taxa(camp, rng.integers(0, len(camp), len(camp))) for _ in range(n)]
    lo, hi = np.percentile(difs, [100 * (1 - conf) / 2, 100 * (1 + conf) / 2])
    return float(obs), float(lo), float(hi)


def teste_proporcao(df, metrica="converteu"):
    """Teste qui-quadrado de duas proporcoes (visita a visita). Devolve
    (taxa_controle, taxa_tratamento, p_valor)."""
    tab = df.groupby("grupo")[metrica].agg(["sum", "count"])
    c, t = tab.loc["controle"], tab.loc["tratamento"]
    tabela = np.array([[t["sum"], t["count"] - t["sum"]],
                       [c["sum"], c["count"] - c["sum"]]])
    p = stats.chi2_contingency(tabela, correction=False).pvalue
    return float(c["sum"] / c["count"]), float(t["sum"] / t["count"]), float(p)
