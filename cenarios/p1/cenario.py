# -*- coding: utf-8 -*-
"""p1: 20 metricas sem efeito real; a 5% espera-se ~1 significativa por acaso,
e nenhuma sobrevive a correcao de Bonferroni (comparacoes multiplas)."""
import datetime
import os
import shutil

import numpy as np
import pandas as pd
from scipy import stats

from liga.cenarios import problema, entrega

NOMES = [
    "tempo_no_site", "paginas_vistas", "itens_no_carrinho", "valor_do_pedido",
    "rolagem_pct", "lista_de_desejos", "buscas_no_site", "fotos_abertas",
    "avaliacoes_lidas", "cupons_vistos", "frete_simulado", "cliques_no_rodape",
    "compartilhamentos", "comentarios", "notificacoes_ok", "tema_escuro",
    "zoom_na_foto", "filtros_usados", "ajuda_aberta", "logout_manual",
]


def _ler():
    df = pd.read_csv(os.path.join(problema("p1"), "metricas.csv"))
    return df, [c for c in df.columns if c != "grupo"]


def _pvalores(df, metricas):
    a = df[df["grupo"] == "A"]
    b = df[df["grupo"] == "B"]
    return np.array([float(stats.ttest_ind(a[m], b[m]).pvalue) for m in metricas])


def abrir():
    pasta = problema("p1")
    os.makedirs(pasta, exist_ok=True)
    rng = np.random.default_rng(21)
    n = 600
    # A e B saem da MESMA distribuicao: nenhum efeito real em nenhuma metrica
    dados = {"grupo": ["A"] * n + ["B"] * n}
    for j, nome in enumerate(NOMES):
        col = np.concatenate([rng.normal(0, 1, n), rng.normal(0, 1, n)])
        dados[nome] = np.round(col, 4)
    pd.DataFrame(dados).to_csv(os.path.join(pasta, "metricas.csv"), index=False)


def desfazer():
    shutil.rmtree(problema("p1"), ignore_errors=True)


def conferir(aberto_em):
    e = entrega("p1")
    if not e:
        return [(False, "falta rodar o seu arquivo: make rodar f=chamados/p1.py")]
    if datetime.datetime.fromisoformat(e["quando"]) < aberto_em:
        return [(False, "a conclusao foi gravada antes de abrir o chamado; rode o arquivo de novo")]
    df, metricas = _ler()
    p = _pvalores(df, metricas)
    n_sig = int((p < 0.05).sum())
    n_corr = int((p < 0.05 / len(metricas)).sum())
    r = []
    if bool(e.get("achado_real")):
        r.append((False, "voce concluiu que ha um achado real; testando %d metricas a 5%%, "
                         "achar ~1 significativa e o esperado so pelo acaso" % len(metricas)))
    else:
        r.append((True, "voce concluiu que NAO ha achado real: e falso positivo de comparacoes multiplas"))
    ns = e.get("n_significativos")
    if ns is None:
        r.append((False, "grave n_significativos: quantas metricas deram p < 0,05"))
    elif int(ns) != n_sig:
        r.append((False, "n_significativos (%s) nao bate: %d metrica(s) dao p < 0,05" % (ns, n_sig)))
    else:
        r.append((True, "%d de %d metricas deram p < 0,05 (o esperado pelo acaso e ~1)" % (n_sig, len(metricas))))
    nc = e.get("n_apos_correcao")
    if nc is None:
        r.append((False, "grave n_apos_correcao: quantas sobram exigindo p < 0,05/%d (Bonferroni)" % len(metricas)))
    elif int(nc) != n_corr:
        r.append((False, "n_apos_correcao (%s) nao bate: com Bonferroni sobram %d metrica(s)" % (nc, n_corr)))
    else:
        r.append((True, "depois da correcao de Bonferroni sobram %d metricas: nada de real" % n_corr))
    return r
