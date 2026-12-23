# 2️⃣ A amostra enviesada

> ⬅️ [etapa anterior](../01_a_amostra/README.md) · Etapa 2 de 9

| | |
|---|---|
| **Notebook** | `notebooks/02_amostra_enviesada.ipynb` |
| **Você constrói** | o erro de ouvir só quem respondeu |
| **A prova** | `make conferir e=2` |
| **Tempo** | cerca de 30 minutos |

## 🎯 Por que esta etapa existe

Tamanho não conserta amostra torta. Se você ouve só quem quis responder, a conta sai viesada — e mais respostas só deixam o número errado mais "confiante". Aqui medimos o viés contra a população inteira.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Como os Vieses Afetam Modelos Previsivos](https://www.youtube.com/shorts/KQkx6nQ5IAk) — corte rápido
- [Aula 04 - Amostragem e população](https://www.youtube.com/watch?v=j1DBGjyPVZ4)
- [Aula 12 - Viés e Responsabilidade do Data Science](https://www.youtube.com/watch?v=kmfpmDpcOuY)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra o JupyterLab e, na pasta `notebooks`, o `02_amostra_enviesada.ipynb`.
2. Rode cada célula com **Shift + Enter**, lendo o texto antes.
3. Seção **2.1**: veja quem respondeu à pesquisa.
4. Seção **2.2**: compare a média dos respondentes com a média real da base e meça o viés.
5. Rode a última seção (a conferência).

## ✍️ Sua vez

Na seção 2.2, calcule `media_resp` (a satisfação média só de quem respondeu) e `vies` (respondentes menos a base inteira). São cerca de 5 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✅ A prova

```bash
make conferir e=2
```

A conferência compara a **sua conclusão** (gravada com `responder()`) com o efeito verdadeiro plantado nos dados, com tolerância. Enquanto a célula «Sua vez» não é preenchida e o notebook não roda, a etapa que você ainda não concluiu reprova.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `dados/...csv nao existe` | Rode `make carregar` no terminal |
| `falta ...` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| a prova reprova depois de rodar | Leia a pista: a conclusão não bateu com o efeito plantado. |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li o texto de cada seção, não só rodei as células
* [ ] Preenchi a célula «Sua vez»
* [ ] `make conferir e=2` deu ✅

---

# ➡️ Continue em [trilha/03_intervalo_de_confianca/README.md](../03_intervalo_de_confianca/README.md)
