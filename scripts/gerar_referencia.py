# -*- coding: utf-8 -*-
"""
Gera liga/referencia.json: os itens de cada etapa (o que o aluno grava) e o
VALOR verdadeiro de cada um, vindo do efeito plantado (gerador/extensao_estatistica.py)
e das simulacoes (liga/simulacoes.py), com as MESMAS sementes dos notebooks.

So para quem MANTEM o repositorio. Rode dentro do container:

    docker compose exec -T jupyter python scripts/gerar_referencia.py

CONFIRA o diff antes de commitar.
"""
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from gerador.extensao_estatistica import gerar  # noqa: E402
from liga import simulacoes as s               # noqa: E402
from liga.momento import carregar              # noqa: E402

tabelas, V = gerar(carregar())
pop = tabelas["populacao"]["valor"].to_numpy()

ep = s.erro_padrao_amostral(pop, n=60)
cobertura = s.cobertura_ic(pop, n=120)
amostra = s.amostra_exemplo(pop, n=120)
_, ic_lo, ic_hi = s.ic_media(amostra)
n_grupo = s.tamanho_amostra(0.3)
poder = s.poder_simulado(0.3, n_grupo)
fwer_sem = s.fwer(corrigir=False)
fwer_com = s.fwer(corrigir=True)
fpr_fixo = s.fpr_fixo()
fpr_esp = s.fpr_espiando()

ref = {
 "1": {"titulo": "A amostra", "itens": {
   "media_populacao": {"tipo": "numero", "valor": V["populacao"]["media"], "rel": 0.01,
                       "texto": "a media verdadeira da populacao"},
   "media_das_medias": {"tipo": "numero", "valor": ep["media_das_medias"], "rel": 0.03,
                        "texto": "a media das medias das amostras"},
   "desvio_das_medias": {"tipo": "numero", "valor": ep["erro_padrao_teorico"], "rel": 0.15,
                         "texto": "a variacao das medias (~ desvio/raiz(n))",
                         "dica": "o desvio-padrao das medias das amostras tem que bater com dp_populacao/sqrt(n)"}}},
 "2": {"titulo": "A amostra enviesada", "itens": {
   "media_respondentes": {"tipo": "numero", "valor": V["pesquisa"]["media_respondentes"], "rel": 0.01,
                          "texto": "a satisfacao media de quem respondeu"},
   "media_base": {"tipo": "numero", "valor": V["pesquisa"]["media_base"], "rel": 0.01,
                  "texto": "a satisfacao media da base inteira"},
   "vies": {"tipo": "numero", "valor": V["pesquisa"]["vies"], "tol": 0.12,
            "texto": "o vies (respondentes - base), medido contra a populacao",
            "dica": "e a diferenca entre a media dos respondentes e a media verdadeira da base"},
   "pesquisa_superestima": {"tipo": "flag", "valor": True,
                            "texto": "a pesquisa superestima a satisfacao"}}},
 "3": {"titulo": "Intervalo de confianca", "itens": {
   "cobertura": {"tipo": "numero", "valor": cobertura, "tol": 0.03,
                 "texto": "fracao dos IC de 95% que contem a media real (~0,95)",
                 "dica": "use o t de Student com o desvio da amostra (ddof=1); cerca de 95% tem que conter"},
   "ic_baixo": {"tipo": "numero", "valor": round(ic_lo, 4), "rel": 0.03,
                "texto": "o limite inferior do IC da amostra-exemplo"},
   "ic_alto": {"tipo": "numero", "valor": round(ic_hi, 4), "rel": 0.03,
               "texto": "o limite superior do IC da amostra-exemplo"}}},
 "4": {"titulo": "Testes e pressupostos", "itens": {
   "normalidade_rejeitada": {"tipo": "flag", "valor": True,
                             "texto": "o teste de normalidade rejeita a normal (dados assimetricos)"},
   "teste_correto": {"tipo": "escolha", "valor": "mann_whitney",
                     "texto": "o teste certo para comparar os dois grupos",
                     "dica": "amostras independentes e assimetricas, sem normalidade: use o nao parametrico"},
   "ha_diferenca": {"tipo": "flag", "valor": True,
                    "texto": "ha diferenca entre pix e boleto (p < 0,05)"}}},
 "5": {"titulo": "Efeito, poder e comparacoes multiplas", "itens": {
   "n_por_grupo": {"tipo": "numero", "valor": n_grupo, "tol": 3,
                   "texto": "tamanho de amostra por grupo para poder 0,80 (d=0,3)"},
   "poder_simulado": {"tipo": "numero", "valor": poder, "tol": 0.05,
                      "texto": "o poder simulado com esse n (~0,80)"},
   "fwer_sem_correcao": {"tipo": "numero", "valor": fwer_sem, "tol": 0.08,
                         "texto": "falso positivo em 20 testes A/A, sem correcao"},
   "fwer_com_correcao": {"tipo": "numero", "valor": fwer_com, "tol": 0.03,
                         "texto": "falso positivo com Bonferroni (~0,05)",
                         "dica": "divida o alpha pelo numero de testes (alpha/m)"}}},
 "6": {"titulo": "Regressao", "itens": {
   "intercepto": {"tipo": "numero", "valor": V["regressao"]["const"], "tol": 7,
                  "texto": "o intercepto plantado"},
   "coef_qtd_itens": {"tipo": "numero", "valor": V["regressao"]["qtd_itens"], "tol": 2,
                      "texto": "o coeficiente de qtd_itens plantado"},
   "coef_peso_kg": {"tipo": "numero", "valor": V["regressao"]["peso_kg"], "tol": 2,
                    "texto": "o coeficiente de peso_kg plantado"},
   "coef_premium": {"tipo": "numero", "valor": V["regressao"]["premium"], "tol": 9,
                    "texto": "o coeficiente de premium plantado"}}},
 "7": {"titulo": "O teste A/B", "itens": {
   "efeito_ic": {"tipo": "ic_contem", "valor": V["experimento_ab"]["lift_absoluto_pp"], "largura_max": 4.0,
                 "texto": "o IC de 95% da diferenca de conversao (pontos percentuais) contem o efeito plantado",
                 "dica": "bootstrap sorteando CLIENTES com reposicao: liga.diferenca_com_ic(df)"},
   "tratamento_melhor": {"tipo": "flag", "valor": True,
                         "texto": "o botao novo converte mais (IC todo acima de zero)"},
   "guardrail_mudou": {"tipo": "flag", "valor": False,
                       "texto": "o guardrail (ticket de quem comprou) mudou?"}}},
 "8": {"titulo": "Espiar antes da hora", "itens": {
   "fpr_fixo": {"tipo": "numero", "valor": fpr_fixo, "tol": 0.02,
                "texto": "falso positivo de UM teste no fim (~0,05)"},
   "fpr_espiando": {"tipo": "numero", "valor": fpr_esp, "tol": 0.06,
                    "texto": "falso positivo de quem espia e para no primeiro p<0,05",
                    "dica": "testar a cada 20 amostras e parar cedo infla MUITO o falso positivo"},
   "espiar_infla": {"tipo": "flag", "valor": True,
                    "texto": "espiar infla o falso positivo (bem acima de 5%)"}}},
 "9": {"titulo": "Correlacao e causa", "itens": {
   "efeito_ingenuo": {"tipo": "numero", "valor": V["desconto"]["efeito_ingenuo"], "tol": 6,
                      "texto": "o efeito do desconto SEM ajustar (enganoso, negativo)"},
   "efeito_ajustado": {"tipo": "numero", "valor": V["desconto"]["efeito_verdadeiro"], "tol": 5,
                       "texto": "o efeito do desconto AJUSTANDO por estado (o verdadeiro, positivo)",
                       "dica": "controle o estado (confundidor): o sinal se inverte e aparece o efeito real"},
   "sinal_inverte": {"tipo": "flag", "valor": True,
                     "texto": "sem ajustar, o sinal do efeito fica errado (paradoxo de Simpson)"}}},
}

with open(os.path.join(RAIZ, "liga", "referencia.json"), "w", encoding="utf-8") as fh:
    json.dump(ref, fh, ensure_ascii=False, indent=1)
    fh.write("\n")
print("escrito: liga/referencia.json")
