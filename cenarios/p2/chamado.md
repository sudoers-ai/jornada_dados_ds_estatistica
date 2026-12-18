# O teste "quase deu": o e-mail novo não funciona?

**De:** Marina, do Marketing

> Testei o e-mail novo contra o atual. A abertura foi de uns 30% no novo contra 23%
> no atual, mas o teste deu **p = 0,08** — não passou de 0,05. Então **não funciona**,
> certo? Vou descartar. Só mandei pra 250 pessoas em cada grupo. Os dados estão em
> `dados/chamados/p2/envios.csv` (uma linha por envio, o grupo e se abriu).

**Está resolvido quando:** você mostra que o teste era **fraco de poder** para o efeito
que interessa (6 pontos: de 20% para 26%) com só 250 por grupo — "não deu significativo"
não é o mesmo que "não funciona" — e grava
`entregar("p2", sem_efeito=False, poder=..., n_necessario=...)`.

## Como resolver

1. Rode o arquivo como veio: `make rodar f=chamados/p2.py`
2. Calcule o **poder** do teste para detectar o efeito relevante (20% → 26%) com 250 por
   grupo. Ele é alto ou baixo?
3. Calcule **quantos** envios por grupo seriam precisos para ter 80% de poder.
4. Corrija a conclusão no `chamados/p2.py` e rode de novo.
5. Confira: `make conferir c=p2`
