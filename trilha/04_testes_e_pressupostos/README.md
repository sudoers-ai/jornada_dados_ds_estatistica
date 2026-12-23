# 4️⃣ Testes e pressupostos

> ⬅️ [etapa anterior](../03_intervalo_de_confianca/README.md) · Etapa 4 de 9

| | |
|---|---|
| **Notebook** | `notebooks/04_testes_e_pressupostos.ipynb` |
| **Você constrói** | o teste certo para cada pergunta |
| **A prova** | `make conferir e=4` |
| **Tempo** | cerca de 30 minutos |

## 🎯 Por que esta etapa existe

Cada teste tem pressupostos. Escolher o teste errado é tão grave quanto errar a conta. Aqui você olha a forma dos dados antes de testar e escolhe o teste que respeita o que você viu.

## ▶️ Passo a passo

1. Abra o JupyterLab e, na pasta `notebooks`, o `04_testes_e_pressupostos.ipynb`.
2. Rode cada célula com **Shift + Enter**, lendo o texto antes.
3. Seção **4.1**: a forma (assimétrica) dos dados.
4. Seção **4.2**: o teste de normalidade (Shapiro-Wilk).
5. Seção **4.3**: escolha o teste certo e rode-o.
6. Rode a última seção (a conferência).

## ✍️ Sua vez

Na seção 4.3 você grava `teste_correto`: a sua escolha entre `t_student`, `mann_whitney` e `qui_quadrado`. A conferência confere se ela combina com o que os dados mostram.

## ✅ A prova

```bash
make conferir e=4
```

A conferência compara a **sua conclusão** (gravada com `responder()`) com o efeito verdadeiro plantado nos dados, com tolerância. Enquanto o notebook não roda, a etapa reprova.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `dados/...csv nao existe` | Rode `make carregar` no terminal |
| a prova reprova depois de rodar | Leia a pista: a conclusão não bateu com o efeito plantado. |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Li o texto de cada seção, não só rodei as células
* [ ] `make conferir e=4` deu ✅

---

# ➡️ Continue em [trilha/05_efeito_e_poder/README.md](../05_efeito_e_poder/README.md)
