# 9️⃣ Correlação e causa

> ⬅️ [etapa anterior](../08_espiar_antes_da_hora/README.md) · Etapa 9 de 9

| | |
|---|---|
| **Notebook** | `notebooks/09_correlacao_e_causa.ipynb` |
| **Você constrói** | o paradoxo de Simpson e o confundidor escondido |
| **A prova** | `make conferir e=9` |
| **Tempo** | cerca de 30 minutos |

## 🎯 Por que esta etapa existe

O desconto ajuda ou atrapalha? Na conta agregada ele parece ruim; dentro de cada estado, ajuda. Os dois não podem estar certos: é o paradoxo de Simpson, causado por um confundidor (o estado). Correlação não é causa.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Correlação: quanto mais próximo de 1, mais forte](https://www.youtube.com/shorts/--VqBkeOmCg) — corte rápido
- [Aula 06 - Correlação: Relação entre variáveis](https://www.youtube.com/watch?v=gAdAnDHBcaA)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra o JupyterLab e, na pasta `notebooks`, o `09_correlacao_e_causa.ipynb`.
2. Rode cada célula com **Shift + Enter**, lendo o texto antes.
3. Seção **9.1**: a conta ingênua (enganosa).
4. Seção **9.2**: o confundidor (o estado).
5. Seção **9.3**: ajuste pelo estado e veja o efeito verdadeiro aparecer.
6. Rode a última seção (a conferência).

## ✍️ Sua vez

Na seção 9.3, refaça a regressão do valor sobre o desconto controlando o estado e guarde o coeficiente do desconto em `ajustado`. São cerca de 10 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✅ A prova

```bash
make conferir e=9
```

A conferência compara a **sua conclusão** (gravada com `responder()`) com o efeito verdadeiro plantado nos dados, com tolerância. Enquanto a célula «Sua vez» não é preenchida e o notebook não roda, a etapa que você ainda não concluiu reprova.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `dados/...csv nao existe` | Rode `make carregar` no terminal |
| `falta ...` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| a prova reprova depois de rodar | Leia a pista: a conclusão não bateu com o efeito plantado. |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=9` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li o texto de cada seção, não só rodei as células
* [ ] Preenchi a célula «Sua vez»
* [ ] `make conferir e=9` deu ✅

---

# 🏁 Trilha completa! Siga para os [desafios](../../desafios/desafios.md) e os [chamados do dia a dia](../../README.md).
