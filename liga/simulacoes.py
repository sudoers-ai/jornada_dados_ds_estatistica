# -*- coding: utf-8 -*-
"""
As simulacoes da disciplina, num lugar so. O notebook de cada etapa chama
estas funcoes, e a referencia (liga/referencia.json) e gerada chamando as
MESMAS funcoes, com as MESMAS sementes. Assim o numero do aluno e o numero
esperado batem sempre - e tudo e deterministico (nada de now()/today()).

So dependem de numpy e scipy.
"""
from __future__ import annotations

import numpy as np
from scipy import stats


def erro_padrao_amostral(populacao, n=60, repeticoes=2000, semente=0):
    """Sorteia 'repeticoes' amostras de tamanho n da populacao e devolve a
    media das medias e o desvio-padrao das medias (o erro-padrao observado).
    O teorema central do limite diz que esse desvio ~ dp_populacao / sqrt(n)."""
    rng = np.random.default_rng(semente)
    pop = np.asarray(populacao, dtype=float)
    medias = np.array([rng.choice(pop, size=n, replace=False).mean() for _ in range(repeticoes)])
    return {
        "media_das_medias": float(medias.mean()),
        "desvio_das_medias": float(medias.std(ddof=1)),
        "erro_padrao_teorico": float(pop.std(ddof=0) / np.sqrt(n)),
    }


def amostra_exemplo(populacao, n=120, semente=3):
    """UMA amostra fixa da populacao (mesma semente => mesma amostra). Serve
    para mostrar um intervalo de confianca concreto, igual para todos."""
    rng = np.random.default_rng(semente)
    return rng.choice(np.asarray(populacao, dtype=float), size=n, replace=False)


def cobertura_ic(populacao, n=60, repeticoes=2000, conf=0.95, semente=0):
    """Fracao de intervalos de confianca de 95% (t de Student) que contem a
    media verdadeira da populacao. Com a teoria certa, fica perto de 95%."""
    rng = np.random.default_rng(semente)
    pop = np.asarray(populacao, dtype=float)
    mu = pop.mean()
    dentro = 0
    for _ in range(repeticoes):
        amostra = rng.choice(pop, size=n, replace=False)
        m = amostra.mean()
        ep = amostra.std(ddof=1) / np.sqrt(n)
        t = stats.t.ppf(1 - (1 - conf) / 2, df=n - 1)
        if m - t * ep <= mu <= m + t * ep:
            dentro += 1
    return float(dentro / repeticoes)


def ic_media(amostra, conf=0.95):
    """Intervalo de confianca da media de UMA amostra (t de Student)."""
    x = np.asarray(amostra, dtype=float)
    n = len(x)
    m = x.mean()
    ep = x.std(ddof=1) / np.sqrt(n)
    t = stats.t.ppf(1 - (1 - conf) / 2, df=n - 1)
    return float(m), float(m - t * ep), float(m + t * ep)


def ic_bootstrap(amostra, estat=np.mean, repeticoes=5000, conf=0.95, semente=0):
    """Intervalo de confianca por bootstrap (percentil)."""
    rng = np.random.default_rng(semente)
    x = np.asarray(amostra, dtype=float)
    valores = np.array([estat(rng.choice(x, size=len(x), replace=True)) for _ in range(repeticoes)])
    lo, hi = np.percentile(valores, [100 * (1 - conf) / 2, 100 * (1 + conf) / 2])
    return float(estat(x)), float(lo), float(hi)


def tamanho_amostra(d, alpha=0.05, poder=0.80):
    """Tamanho de amostra POR GRUPO para detectar um efeito de Cohen d, com
    um teste t de duas amostras bilateral (formula fechada, sem statsmodels)."""
    z_a = stats.norm.ppf(1 - alpha / 2)
    z_b = stats.norm.ppf(poder)
    return int(np.ceil(2 * ((z_a + z_b) / d) ** 2))


def poder_simulado(d, n, alpha=0.05, repeticoes=2000, semente=0):
    """Fracao de experimentos (duas amostras normais, diferenca de medias d*sigma,
    sigma=1) em que o teste t rejeita H0. Deve chegar perto do poder planejado."""
    rng = np.random.default_rng(semente)
    rejeitou = 0
    for _ in range(repeticoes):
        a = rng.normal(0, 1, n)
        b = rng.normal(d, 1, n)
        if stats.ttest_ind(a, b).pvalue < alpha:
            rejeitou += 1
    return float(rejeitou / repeticoes)


def fwer(m=20, alpha=0.05, corrigir=False, repeticoes=2000, semente=0):
    """Taxa de erro por FAMILIA: em m testes A/A (SEM efeito nenhum), com que
    frequencia pelo menos um da 'significativo'? Sem correcao, explode; com
    Bonferroni (alpha/m), volta para perto de alpha."""
    rng = np.random.default_rng(semente)
    corte = alpha / m if corrigir else alpha
    erros = 0
    for _ in range(repeticoes):
        houve = False
        for _ in range(m):
            a = rng.normal(0, 1, 200)
            b = rng.normal(0, 1, 200)
            if stats.ttest_ind(a, b).pvalue < corte:
                houve = True
        erros += int(houve)
    return float(erros / repeticoes)


def fpr_fixo(n=400, alpha=0.05, repeticoes=2000, semente=0):
    """Falso positivo de UM teste no fim (horizonte fixo), sem efeito. ~ alpha."""
    rng = np.random.default_rng(semente)
    erros = 0
    for _ in range(repeticoes):
        a = rng.normal(0, 1, n)
        b = rng.normal(0, 1, n)
        if stats.ttest_ind(a, b).pvalue < alpha:
            erros += 1
    return float(erros / repeticoes)


def fpr_espiando(n=400, passo=20, alpha=0.05, repeticoes=2000, semente=0):
    """Falso positivo de quem ESPIA: testa a cada 'passo' amostras e para no
    primeiro p<alpha. Sem efeito nenhum, a taxa fica MUITO acima de alpha."""
    rng = np.random.default_rng(semente)
    erros = 0
    for _ in range(repeticoes):
        a = rng.normal(0, 1, n)
        b = rng.normal(0, 1, n)
        parou = False
        for k in range(passo, n + 1, passo):
            if k < 2:
                continue
            if stats.ttest_ind(a[:k], b[:k]).pvalue < alpha:
                parou = True
                break
        erros += int(parou)
    return float(erros / repeticoes)
