# 8️⃣ Espiar antes da hora

> ⬅️ [etapa anterior](../07_teste_ab/README.md) · Etapa 8 de 9

| | |
|---|---|
| **Notebook** | `notebooks/08_espiar_antes_da_hora.ipynb` |
| **Você constrói** | o erro de parar quando dá certo |
| **A prova** | `make conferir e=8` |
| **Tempo** | cerca de 30 minutos |

## 🎯 Por que esta etapa existe

A tentação de todo A/B é ficar olhando o resultado e parar assim que der significativo. Parece inofensivo e é um dos erros mais caros: mesmo sem efeito nenhum, espiar faz o falso positivo disparar.

## ▶️ Passo a passo

1. Abra o JupyterLab e, na pasta `notebooks`, o `08_espiar_antes_da_hora.ipynb`.
2. Rode cada célula com **Shift + Enter**, lendo o texto antes.
3. Seção **8.1**: um teste no fim (jeito certo): falso positivo ~5%.
4. Seção **8.2**: espiando e parando cedo (jeito errado): o falso positivo explode.
5. Rode a última seção (a conferência).

## ✅ A prova

```bash
make conferir e=8
```

A conferência compara a **sua conclusão** (gravada com `responder()`) com o efeito verdadeiro plantado nos dados, com tolerância. Enquanto o notebook não roda, a etapa reprova.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `dados/...csv nao existe` | Rode `make carregar` no terminal |
| a prova reprova depois de rodar | Leia a pista: a conclusão não bateu com o efeito plantado. |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=8` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li o texto de cada seção, não só rodei as células
* [ ] `make conferir e=8` deu ✅

---

# ➡️ Continue em [trilha/09_correlacao_e_causa/README.md](../09_correlacao_e_causa/README.md)
