# -*- coding: utf-8 -*-
"""A trilha: numero da etapa, nome e pasta do roteiro."""

ETAPAS = [
    (1, "A amostra",                              "01_a_amostra"),
    (2, "A amostra enviesada",                    "02_amostra_enviesada"),
    (3, "Intervalo de confianca",                 "03_intervalo_de_confianca"),
    (4, "Testes e pressupostos",                  "04_testes_e_pressupostos"),
    (5, "Efeito, poder e comparacoes multiplas",  "05_efeito_e_poder"),
    (6, "Regressao",                              "06_regressao"),
    (7, "O teste A/B",                            "07_teste_ab"),
    (8, "Espiar antes da hora",                   "08_espiar_antes_da_hora"),
    (9, "Correlacao e causa",                     "09_correlacao_e_causa"),
]


def pasta(n):
    return "trilha/%s" % ETAPAS[n - 1][2]


def notebook(n):
    return "notebooks/%s.ipynb" % ETAPAS[n - 1][2]


def nome(n):
    return ETAPAS[n - 1][1]
