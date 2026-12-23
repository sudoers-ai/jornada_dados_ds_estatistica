# 6️⃣ Regressão

> ⬅️ [etapa anterior](../05_efeito_e_poder/README.md) · Etapa 6 de 9

| | |
|---|---|
| **Notebook** | `notebooks/06_regressao.ipynb` |
| **Você constrói** | o que explica o valor do pedido |
| **A prova** | `make conferir e=6` |
| **Tempo** | cerca de 30 minutos |

## 🎯 Por que esta etapa existe

A regressão responde "o que explica o valor do pedido, e quanto cada coisa pesa?". Aqui o valor foi construído por uma fórmula conhecida mais ruído — então dá para ver a regressão recuperar os coeficientes plantados.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Regressão Linear: o modelo mais simples de todos](https://www.youtube.com/shorts/Xr8maR6dN74) — corte rápido
- [Aula 01 - Modelagem Supervisionada - Regressão](https://www.youtube.com/watch?v=eKaOJot51bM)
- [Aula 06 - Correlação: Relação entre variáveis](https://www.youtube.com/watch?v=gAdAnDHBcaA)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra o JupyterLab e, na pasta `notebooks`, o `06_regressao.ipynb`.
2. Rode cada célula com **Shift + Enter**, lendo o texto antes.
3. Seção **6.1**: ajuste o modelo (statsmodels).
4. Seção **6.2**: leia os coeficientes e veja que os IC contêm os valores plantados.
5. Rode a última seção (a conferência).

## ✍️ Sua vez

Na seção 6.1, ajuste a regressão de `valor` sobre `qtd_itens`, `peso_kg` e `premium` e guarde o resultado em `modelo`. São cerca de 10 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✅ A prova

```bash
make conferir e=6
```

A conferência compara a **sua conclusão** (gravada com `responder()`) com o efeito verdadeiro plantado nos dados, com tolerância. Enquanto a célula «Sua vez» não é preenchida e o notebook não roda, a etapa que você ainda não concluiu reprova.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `dados/...csv nao existe` | Rode `make carregar` no terminal |
| `falta ...` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| a prova reprova depois de rodar | Leia a pista: a conclusão não bateu com o efeito plantado. |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li o texto de cada seção, não só rodei as células
* [ ] Preenchi a célula «Sua vez»
* [ ] `make conferir e=6` deu ✅

---

# ➡️ Continue em [trilha/07_teste_ab/README.md](../07_teste_ab/README.md)
