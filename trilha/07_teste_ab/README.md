# 7️⃣ O teste A/B

> ⬅️ [etapa anterior](../06_regressao/README.md) · Etapa 7 de 9

| | |
|---|---|
| **Notebook** | `notebooks/07_teste_ab.ipynb` |
| **Você constrói** | o desenho com guardrails e a análise do botão novo |
| **A prova** | `make conferir e=7` |
| **Tempo** | cerca de 30 minutos |

## 🎯 Por que esta etapa existe

"O botão novo aumentou as vendas em 8%." Aumentou mesmo, ou foi sorte? Esta é a etapa que a história pede: um experimento com randomização por cliente, métrica primária, guardrail e um intervalo de confiança que separa efeito de acaso.

## ▶️ Passo a passo

1. Abra o JupyterLab e, na pasta `notebooks`, o `07_teste_ab.ipynb`.
2. Rode cada célula com **Shift + Enter**, lendo o texto antes.
3. Seção **7.1**: a conversão de cada grupo.
4. Seção **7.2**: o efeito com intervalo de confiança (bootstrap de clientes).
5. Seção **7.3**: o guardrail que não pode piorar.
6. Rode a última seção (a conferência).

## ✍️ Sua vez

Na seção 7.2, calcule o intervalo de 95% da diferença de conversão (`baixo` e `alto`) e decida em `tratamento_melhor` se o botão novo converte mais (`True` ou `False`). A análise A/B reaproveita o desenho do `jornada_dados_mlops`. São cerca de 10 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✅ A prova

```bash
make conferir e=7
```

A conferência compara a **sua conclusão** (gravada com `responder()`) com o efeito verdadeiro plantado nos dados, com tolerância. Enquanto a célula «Sua vez» não é preenchida e o notebook não roda, a etapa que você ainda não concluiu reprova.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `dados/...csv nao existe` | Rode `make carregar` no terminal |
| `falta ...` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| a prova reprova depois de rodar | Leia a pista: a conclusão não bateu com o efeito plantado. |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=7` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li o texto de cada seção, não só rodei as células
* [ ] Preenchi a célula «Sua vez»
* [ ] `make conferir e=7` deu ✅

---

# ➡️ Continue em [trilha/08_espiar_antes_da_hora/README.md](../08_espiar_antes_da_hora/README.md)
