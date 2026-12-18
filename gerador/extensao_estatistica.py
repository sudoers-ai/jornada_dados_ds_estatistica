# -*- coding: utf-8 -*-
"""
EXTENSAO de estatistica da Liga Sudoers: os EFEITOS VERDADEIROS PLANTADOS.

A diferenca desta disciplina para as outras: aqui o repositorio nao sabe so
"qual e a tabela certa", ele sabe qual e a RESPOSTA certa. Cada conjunto e
construido com um efeito conhecido - uma diferenca de verdade entre dois
grupos, um coeficiente, um vies de resposta - e a conferencia compara a
CONCLUSAO do aluno com esse efeito plantado, com tolerancia.

Esta e uma EXTENSAO do momento: le o nucleo canonico da Liga (as pessoas e os
pedidos do momento, ex. v1-padrao-2026-09, mesma semente 42, mesmo id 1) e,
SEM alterar uma linha dele, acrescenta o que cada etapa precisa, de forma DETERMINISTICA:
mesma semente => exatamente os mesmos dados e a mesma verdade.

    from liga.momento import carregar
    from gerador.extensao_estatistica import gerar
    tabelas, verdade = gerar(carregar())   # {nome: DataFrame}, {chave: valor}

A data de referencia e a do momento (hoje = 01/09/2026): nada de now()/today().
"""
from __future__ import annotations

import numpy as np
import pandas as pd

SEMENTE = 42


def _populacao_pedidos(u):
    """Uma linha por pedido da Liga: cliente, categoria principal e valor."""
    linhas = []
    for ped in u.pedidos:
        itens = ped["itens"]
        principal = max(itens, key=lambda it: it["valor_total"])
        linhas.append({
            "id_pedido": ped["id"],
            "id_cliente": ped["id_pessoa"],
            "categoria": principal["categoria"],
            "qtd_itens": sum(it["qtde"] for it in itens),
            "valor": round(float(ped["valor_total"]), 2),
        })
    df = pd.DataFrame(linhas).sort_values("id_pedido").reset_index(drop=True)
    return df


def gerar(nucleo=None, semente: int = SEMENTE):
    if nucleo is None:
        from liga.momento import carregar
        nucleo = carregar()
    u = nucleo
    rng = np.random.default_rng(semente)
    tabelas, verdade = {}, {}

    # ======================================================================
    # POPULACAO (etapas 1, 3) - os pedidos da Liga sao a populacao inteira.
    # ======================================================================
    pop = _populacao_pedidos(u)
    tabelas["populacao"] = pop
    valores = pop["valor"].to_numpy()
    media_pop = float(valores.mean())
    dp_pop = float(valores.std(ddof=0))
    verdade["populacao"] = {
        "n": int(len(valores)),
        "media": round(media_pop, 4),
        "mediana": round(float(np.median(valores)), 4),
        "desvio_padrao": round(dp_pop, 4),
    }

    # ======================================================================
    # PESQUISA DE SATISFACAO (etapa 2) - vies de nao resposta.
    # Cada cliente tem uma satisfacao verdadeira (0 a 10). Quem responde a
    # pesquisa NAO e sorteado ao acaso: quanto mais satisfeito, mais responde.
    # A media dos respondentes fica ACIMA da media verdadeira da base.
    # ======================================================================
    clientes = sorted({p["id"] for p in u.pessoas})
    n_cli = len(clientes)
    satisfacao = np.clip(rng.normal(6.5, 2.0, n_cli), 0, 10)
    # propensao a responder cresce com a satisfacao (vies de nao resposta)
    p_resp = 1 / (1 + np.exp(-(satisfacao - 7.0) / 1.2))
    respondeu = rng.random(n_cli) < p_resp
    pesquisa = pd.DataFrame({
        "id_cliente": clientes,
        "satisfacao": np.round(satisfacao, 2),
        "respondeu": respondeu,
    })
    tabelas["pesquisa"] = pesquisa
    media_base = float(satisfacao.mean())
    media_resp = float(satisfacao[respondeu].mean())
    verdade["pesquisa"] = {
        "media_base": round(media_base, 4),
        "media_respondentes": round(media_resp, 4),
        "vies": round(media_resp - media_base, 4),
        "taxa_resposta": round(float(respondeu.mean()), 4),
    }

    # ======================================================================
    # PAGAMENTOS (etapa 4) - escolher o teste certo.
    # Ticket por forma de pagamento, MUITO assimetrico (log-normal): a media
    # engana e a normalidade nao vale -> o teste certo e nao parametrico
    # (Mann-Whitney). Ha uma diferenca de verdade entre pix e boleto.
    # ======================================================================
    n_pix, n_bol = 900, 700
    pix = rng.lognormal(mean=5.25, sigma=0.9, size=n_pix)     # mediana ~ e^5.25
    boleto = rng.lognormal(mean=5.00, sigma=0.9, size=n_bol)  # mediana menor
    pag = pd.DataFrame({
        "forma": (["pix"] * n_pix) + (["boleto"] * n_bol),
        "valor": np.round(np.concatenate([pix, boleto]), 2),
    }).sample(frac=1, random_state=semente).reset_index(drop=True)
    tabelas["pagamentos"] = pag
    verdade["pagamentos"] = {
        "mediana_pix": round(float(np.median(pix)), 4),
        "mediana_boleto": round(float(np.median(boleto)), 4),
        "ha_diferenca": True,
        "teste_correto": "mann_whitney",
    }

    # ======================================================================
    # REGRESSAO (etapa 6) - coeficientes plantados.
    # valor = b0 + b1*qtd_itens + b2*peso_kg + b3*premium + ruido
    # ======================================================================
    n_reg = 2000
    b0, b1, b2, b3 = 30.0, 18.0, 7.0, 120.0
    qtd_itens = rng.integers(1, 6, n_reg).astype(float)
    peso_kg = np.round(rng.gamma(2.0, 2.5, n_reg), 2)
    premium = (rng.random(n_reg) < 0.3).astype(float)
    ruido = rng.normal(0, 25, n_reg)
    valor_reg = b0 + b1 * qtd_itens + b2 * peso_kg + b3 * premium + ruido
    reg = pd.DataFrame({
        "qtd_itens": qtd_itens.astype(int),
        "peso_kg": peso_kg,
        "premium": premium.astype(int),
        "valor": np.round(valor_reg, 2),
    })
    tabelas["regressao"] = reg
    verdade["regressao"] = {
        "const": b0, "qtd_itens": b1, "peso_kg": b2, "premium": b3,
    }

    # ======================================================================
    # EXPERIMENTO A/B (etapa 7) - o botao novo.
    # Randomizacao POR CLIENTE em controle/tratamento. Metrica primaria:
    # conversao (a visita virou compra). O botao novo aumenta a conversao
    # de verdade. Guardrail: o ticket entre quem comprou NAO muda.
    # ======================================================================
    n_vis = 6000
    cli_ab = rng.integers(1, n_cli + 1, n_vis)
    # o grupo e sorteado por cliente (nao por visita): a unidade e o cliente
    grupo_do_cliente = {c: ("tratamento" if rng.random() < 0.5 else "controle")
                        for c in range(1, n_cli + 1)}
    grupo = np.array([grupo_do_cliente[c] for c in cli_ab])
    p_controle = 0.120
    lift_rel = 0.18                     # +18% relativo de verdade
    p_trat = p_controle * (1 + lift_rel)
    prob = np.where(grupo == "tratamento", p_trat, p_controle)
    converteu = (rng.random(n_vis) < prob).astype(int)
    ticket = np.round(rng.lognormal(mean=5.1, sigma=0.6, size=n_vis), 2)  # guardrail: igual nos dois
    ab = pd.DataFrame({
        "id_cliente": cli_ab,
        "grupo": grupo,
        "converteu": converteu,
        "ticket": ticket,
    })
    tabelas["experimento_ab"] = ab
    verdade["experimento_ab"] = {
        "conversao_controle": round(p_controle, 4),
        "conversao_tratamento": round(p_trat, 4),
        "lift_relativo": round(lift_rel, 4),
        "lift_absoluto_pp": round(100 * (p_trat - p_controle), 4),
        "tratamento_melhor": True,
        "guardrail_mudou": False,
    }

    # ======================================================================
    # DESCONTO x ESTADO (etapa 9) - paradoxo de Simpson.
    # Dentro de CADA estado, o desconto aumenta o gasto (efeito verdadeiro
    # positivo). Mas os estados que mais dao desconto sao os de ticket mais
    # baixo (confundidor) -> na conta agregada o desconto parece piorar.
    # ======================================================================
    estados = ["SP", "MG", "RJ", "BA", "CE"]
    base_estado = {"SP": 320.0, "MG": 300.0, "RJ": 310.0, "BA": 180.0, "CE": 170.0}
    # estados mais baratos dao MAIS desconto (a fonte da confusao)
    p_desc_estado = {"SP": 0.15, "MG": 0.20, "RJ": 0.18, "BA": 0.70, "CE": 0.75}
    efeito_desc = 25.0                  # desconto soma R$25 em QUALQUER estado
    n_s = 5000
    uf_s = rng.choice(estados, size=n_s, p=[0.25, 0.22, 0.18, 0.18, 0.17])
    desc = (rng.random(n_s) < np.array([p_desc_estado[e] for e in uf_s])).astype(int)
    base = np.array([base_estado[e] for e in uf_s])
    valor_s = base + efeito_desc * desc + rng.normal(0, 40, n_s)
    simpson = pd.DataFrame({
        "estado": uf_s,
        "desconto": desc,
        "valor": np.round(valor_s, 2),
    })
    tabelas["desconto"] = simpson
    # efeito ingenuo (agregado, sem controlar estado): coef de uma regressao simples
    import numpy.linalg as la
    Xi = np.column_stack([np.ones(n_s), desc])
    beta_i = la.lstsq(Xi, valor_s, rcond=None)[0]
    verdade["desconto"] = {
        "efeito_verdadeiro": efeito_desc,
        "efeito_ingenuo": round(float(beta_i[1]), 4),
    }

    return tabelas, verdade


if __name__ == "__main__":
    from liga.momento import carregar
    tabs, verd = gerar(carregar())
    import json
    for nome, df in tabs.items():
        print("%-16s %6d linhas  %s" % (nome, len(df), list(df.columns)))
    print(json.dumps(verd, ensure_ascii=False, indent=2))
