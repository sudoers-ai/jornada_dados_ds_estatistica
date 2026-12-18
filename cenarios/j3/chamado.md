# O Acre converte 25%, foco de marketing lá?

**De:** Eduardo, da Diretoria Comercial

> Puxei a conversão por estado e o **Acre (AC) converte 25%** — o dobro da média!
> Quero realocar o orçamento de marketing pra lá. Confere comigo? Os dados estão
> em `dados/chamados/j3/estados.csv` (uma linha por visita, com o estado).

**Está resolvido quando:** você mostra que os 25% do AC vêm de **pouquíssimas
visitas** e têm um intervalo de confiança enorme — não dá para afirmar que o AC
é diferente — e grava `entregar("j3", confiavel=False, ic_baixo=..., ic_alto=...)`.

## Como resolver

1. Rode o arquivo como veio: `make rodar f=chamados/j3.py`
2. Olhe **quantas visitas** o AC teve, não só a porcentagem.
3. Calcule o intervalo de confiança da proporção do AC. Ele é largo?
4. Corrija a conclusão no `chamados/j3.py` e rode de novo.
5. Confira: `make conferir c=j3`
