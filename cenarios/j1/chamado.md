# O ticket médio subiu, ou foi um cliente só?

**De:** Eduardo, da Diretoria Comercial

> Vi no painel que o **ticket médio desta semana** pulou de uns R$ 230 para quase
> R$ 900! Já vou avisar a diretoria que a estratégia funcionou. Mas o pessoal de
> dados pediu pra você confirmar antes. Está tudo em `dados/chamados/j1/` (os
> pedidos dos meses anteriores e os desta semana).

**Está resolvido quando:** você mostra que o ticket **típico** (a mediana) não
mudou — a média subiu por causa de uns poucos pedidos gigantes — e grava a
conclusão com `entregar("j1", subiu_de_verdade=False, mediana_semana=...)`.

## Como resolver

1. Rode o arquivo como veio: `make rodar f=chamados/j1.py`
2. No lugar de comparar só a média, olhe a **mediana** das duas amostras.
3. Procure os pedidos muito acima do normal: quantos são, e quanto pesam na média?
4. Corrija a conclusão no `chamados/j1.py` e rode de novo.
5. Confira: `make conferir c=j1`

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [House Prices: entendendo a distribuição dos dados](https://www.youtube.com/shorts/rF3FS_5lBWg) — corte rápido
<!-- videos:fim -->
