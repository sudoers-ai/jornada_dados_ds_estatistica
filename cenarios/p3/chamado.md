# A pesquisa deu satisfação 7,4. É esse o número?

**De:** Carla, do Atendimento

> Mandei a pesquisa de satisfação pra toda a base e a nota média das respostas deu
> **7,4**! Vou reportar que os clientes estão satisfeitos. O detalhe: menos da metade
> respondeu. Em `dados/chamados/p3/clientes.csv` tem **todos** os clientes — a
> satisfação que o suporte já registrava de cada um (coluna `satisfacao`) e se a pessoa
> **respondeu** a pesquisa (coluna `respondeu`).

**Está resolvido quando:** você mostra que quem respondeu é, em média, **mais satisfeito**
que a base inteira — a pesquisa tem **viés de não resposta** e superestima a satisfação — e
grava `entregar("p3", representa_todos=False, media_respondentes=..., media_base=...)`.

## Como resolver

1. Rode o arquivo como veio: `make rodar f=chamados/p3.py`
2. Compare a média de `satisfacao` **só dos respondentes** com a média de **todos**.
3. A diferença é grande? Quem deixou de responder puxa a média para onde?
4. Corrija a conclusão no `chamados/p3.py` e rode de novo.
5. Confira: `make conferir c=p3`
