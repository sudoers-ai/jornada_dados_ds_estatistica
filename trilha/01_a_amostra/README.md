# 1️⃣ A amostra

> ⬅️ [README principal](../../README.md) · Etapa 1 de 9

| | |
|---|---|
| **Notebook** | `notebooks/01_a_amostra.ipynb` |
| **Você constrói** | a estimativa com amostras diferentes |
| **A prova** | `make conferir e=1` |
| **Tempo** | cerca de 30 minutos |

## 🎯 Por que esta etapa existe

Você quase nunca vê a população inteira — vê uma amostra. Esta etapa mostra quanta variação esperar de uma amostra para outra, e que essa variação segue uma regra (o erro-padrão cai com a raiz do tamanho da amostra).

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 04 - Amostragem e população](https://www.youtube.com/watch?v=j1DBGjyPVZ4)
- [Aula 05 - Medidas de dispersão](https://www.youtube.com/watch?v=OQwU-hSo3kw)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra o JupyterLab e, na pasta `notebooks`, o `01_a_amostra.ipynb`.
2. Rode cada célula com **Shift + Enter**, lendo o texto antes.
3. Seção **1.1**: veja a média e o desvio reais da população.
4. Seção **1.2**: sorteie amostras e repare que a média muda a cada uma.
5. Seção **1.3**: compare o desvio observado das médias com o teórico (desvio / raiz de n).
6. Rode a última seção (a conferência).

## ✍️ Sua vez

Na seção 1.3, sorteie 2000 amostras de 60 pedidos e guarde a média de cada uma na lista `medias`. São cerca de 10 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✅ A prova

```bash
make conferir e=1
```

A conferência compara a **sua conclusão** (gravada com `responder()`) com o efeito verdadeiro plantado nos dados, com tolerância. Enquanto a célula «Sua vez» não é preenchida e o notebook não roda, a etapa que você ainda não concluiu reprova.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `dados/...csv nao existe` | Rode `make carregar` no terminal |
| `falta ...` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| a prova reprova depois de rodar | Leia a pista: a conclusão não bateu com o efeito plantado. |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li o texto de cada seção, não só rodei as células
* [ ] Preenchi a célula «Sua vez»
* [ ] `make conferir e=1` deu ✅

---

# ➡️ Continue em [trilha/02_amostra_enviesada/README.md](../02_amostra_enviesada/README.md)
