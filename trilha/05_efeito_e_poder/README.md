# 5️⃣ Efeito, poder e comparações múltiplas

> ⬅️ [etapa anterior](../04_testes_e_pressupostos/README.md) · Etapa 5 de 9

| | |
|---|---|
| **Notebook** | `notebooks/05_efeito_e_poder.ipynb` |
| **Você constrói** | o tamanho da amostra antes do teste |
| **A prova** | `make conferir e=5` |
| **Tempo** | cerca de 30 minutos |

## 🎯 Por que esta etapa existe

Antes de rodar o teste: de que tamanho é o efeito que vale a pena detectar, e quantos dados preciso para enxergá-lo? E depois: se você olha vinte métricas, alguma vai dar "significativa" só por acaso.

## ▶️ Passo a passo

1. Abra o JupyterLab e, na pasta `notebooks`, o `05_efeito_e_poder.ipynb`.
2. Rode cada célula com **Shift + Enter**, lendo o texto antes.
3. Seção **5.1**: o tamanho de amostra para 80% de poder.
4. Seção **5.2**: a simulação que confirma o poder.
5. Seção **5.3**: o alarme falso das comparações múltiplas e a correção de Bonferroni.
6. Rode a última seção (a conferência).

## ✍️ Sua vez

Na seção 5.1, calcule quantas observações por grupo o experimento precisa e guarde em `n`. São cerca de 5 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✅ A prova

```bash
make conferir e=5
```

A conferência compara a **sua conclusão** (gravada com `responder()`) com o efeito verdadeiro plantado nos dados, com tolerância. Enquanto a célula «Sua vez» não é preenchida e o notebook não roda, a etapa que você ainda não concluiu reprova.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `dados/...csv nao existe` | Rode `make carregar` no terminal |
| `falta ...` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| a prova reprova depois de rodar | Leia a pista: a conclusão não bateu com o efeito plantado. |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li o texto de cada seção, não só rodei as células
* [ ] Preenchi a célula «Sua vez»
* [ ] `make conferir e=5` deu ✅

---

# ➡️ Continue em [trilha/06_regressao/README.md](../06_regressao/README.md)
