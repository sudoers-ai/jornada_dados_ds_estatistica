# 3️⃣ Intervalo de confiança

> ⬅️ [etapa anterior](../02_amostra_enviesada/README.md) · Etapa 3 de 9

| | |
|---|---|
| **Notebook** | `notebooks/03_intervalo_de_confianca.ipynb` |
| **Você constrói** | o ticket médio com a incerteza, também por bootstrap |
| **A prova** | `make conferir e=3` |
| **Tempo** | cerca de 30 minutos |

## 🎯 Por que esta etapa existe

Um número sozinho esconde a incerteza. O intervalo de confiança diz a faixa onde a média real provavelmente está. "95% de confiança" é uma promessa sobre o método: repetindo a coleta, cerca de 95% dos intervalos contêm o valor real.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Análise Estatística  Reduzindo Ignorância, Revelando o Futuro](https://www.youtube.com/shorts/HFWOvWpJG7I) — corte rápido
- [Aula 05 - Medidas de dispersão](https://www.youtube.com/watch?v=OQwU-hSo3kw)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra o JupyterLab e, na pasta `notebooks`, o `03_intervalo_de_confianca.ipynb`.
2. Rode cada célula com **Shift + Enter**, lendo o texto antes.
3. Seção **3.1**: o intervalo de uma amostra pela distribuição t.
4. Seção **3.2**: o mesmo, por bootstrap.
5. Seção **3.3**: a simulação que confirma a cobertura de ~95%.
6. Rode a última seção (a conferência).

## ✍️ Sua vez

Na seção 3.1, calcule o intervalo de 95% da média da amostra (t de Student) e guarde os limites em `baixo` e `alto`. São cerca de 10 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✅ A prova

```bash
make conferir e=3
```

A conferência compara a **sua conclusão** (gravada com `responder()`) com o efeito verdadeiro plantado nos dados, com tolerância. Enquanto a célula «Sua vez» não é preenchida e o notebook não roda, a etapa que você ainda não concluiu reprova.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `dados/...csv nao existe` | Rode `make carregar` no terminal |
| `falta ...` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| a prova reprova depois de rodar | Leia a pista: a conclusão não bateu com o efeito plantado. |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li o texto de cada seção, não só rodei as células
* [ ] Preenchi a célula «Sua vez»
* [ ] `make conferir e=3` deu ✅

---

# ➡️ Continue em [trilha/04_testes_e_pressupostos/README.md](../04_testes_e_pressupostos/README.md)
