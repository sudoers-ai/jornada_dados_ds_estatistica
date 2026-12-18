# -*- coding: utf-8 -*-
"""
Os dados da disciplina, lidos de dados/*.csv. Nos notebooks:

    from liga import populacao, pesquisa, pagamentos, regressao, experimento_ab, desconto

Os arquivos sao gerados do momento + gerador/extensao_estatistica.py, de forma deterministica
(mesma semente => mesmos dados). Para (re)gerar:

    make carregar            (ou make subir, na primeira vez)
"""
from __future__ import annotations

import os

import pandas as pd

from liga.banco import A, DADOS, F, R

TABELAS = ("populacao", "pesquisa", "pagamentos", "regressao", "experimento_ab", "desconto")


def gerar(semente=42):
    """Materializa dados/*.csv do momento + extensao. Deterministico."""
    from liga.momento import carregar
    from gerador.extensao_estatistica import gerar as _gerar
    os.makedirs(DADOS, exist_ok=True)
    tabelas, _ = _gerar(carregar(), semente)
    for nome, df in tabelas.items():
        df.to_csv(os.path.join(DADOS, nome + ".csv"), index=False)
    return list(tabelas)


def _ler(nome):
    caminho = os.path.join(DADOS, nome + ".csv")
    if not os.path.exists(caminho):
        raise RuntimeError("%sdados/%s.csv nao existe.%s Rode no terminal: make carregar"
                           % (R, nome, F))
    return pd.read_csv(caminho)


def populacao():
    """Todos os pedidos da Liga: a POPULACAO inteira (id_cliente, categoria, qtd_itens, valor)."""
    return _ler("populacao")


def pesquisa():
    """A pesquisa de satisfacao: satisfacao verdadeira de cada cliente e quem respondeu."""
    return _ler("pesquisa")


def pagamentos():
    """O ticket por forma de pagamento (pix e boleto), bem assimetrico."""
    return _ler("pagamentos")


def regressao():
    """A tabela do modelo de valor do pedido (qtd_itens, peso_kg, premium, valor)."""
    return _ler("regressao")


def experimento_ab():
    """As visitas do experimento do botao novo (id_cliente, grupo, converteu, ticket)."""
    return _ler("experimento_ab")


def desconto():
    """Pedidos com desconto e estado: o confundidor do paradoxo de Simpson."""
    return _ler("desconto")


if __name__ == "__main__":
    print("gerando dados/...")
    for nome in gerar():
        print("  escrito: dados/%s.csv" % nome)
