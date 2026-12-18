# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina. Nos notebooks:

    from liga import (populacao, pesquisa, pagamentos, regressao, experimento_ab,
                      desconto, responder, conferir, progresso, simulacoes)

    populacao()                  -> os pedidos da Liga (a populacao inteira)
    simulacoes.cobertura_ic(...) -> as simulacoes da disciplina (num lugar so)
    responder(3, cobertura=c)    -> grava a sua conclusao da etapa
    conferir(3)                  -> a prova da etapa 3
    progresso()                  -> o seu placar na trilha
"""
from liga import simulacoes                                           # noqa: F401
from liga.dados import (populacao, pesquisa, pagamentos, regressao,   # noqa: F401
                        experimento_ab, desconto)
from liga.experimento import diferenca_com_ic, teste_proporcao        # noqa: F401
from liga.respostas import responder, resposta                        # noqa: F401
from liga.conferir import conferir                                    # noqa: F401
from liga.progresso import progresso                                  # noqa: F401
