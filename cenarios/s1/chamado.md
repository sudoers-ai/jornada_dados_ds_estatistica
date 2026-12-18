# O desconto ajuda em todo estado e piora no total

**De:** Rafaela, da Controladoria

> Testei um **cupom de desconto**. Olhei a conversão por estado: em **todo estado**, quem
> recebeu o cupom converteu **mais** que quem não recebeu. Mas quando junto tudo, quem
> recebeu o cupom converteu **menos** no total! Isso faz algum sentido? Devo matar o cupom?
> Os dados estão em `dados/chamados/s1/pedidos.csv` (uma linha por visita: `estado`,
> `recebeu_cupom` e `converteu`).

**Está resolvido quando:** você reconhece o **paradoxo de Simpson** — o cupom foi dado
mais a estados que convertem pouco, e isso inverte o número total — mostra que, **ajustando
por estado**, o cupom **ajuda**, e grava
`entregar("s1", ajuda=True, efeito_bruto=..., efeito_ajustado=...)`.

## Como resolver

1. Rode o arquivo como veio: `make rodar f=chamados/s1.py`
2. Calcule a conversão com e sem cupom **no total** (o efeito bruto). Dá negativo?
3. Agora **por estado**: a diferença (com − sem) é positiva em cada um?
4. Combine as diferenças por estado numa média ponderada pelo tamanho do estado (o efeito
   ajustado). Corrija a conclusão no `chamados/s1.py` e rode de novo.
5. Confira: `make conferir c=s1`
