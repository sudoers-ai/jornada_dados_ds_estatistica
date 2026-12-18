# O checkout novo converte mais. Sobe pra todo mundo?

**De:** Elisa, de Produto

> O **checkout novo** (grupo B) aumentou a conversão: 16% contra 12% do atual (A), e deu
> significativo! Já quero subir pra 100% dos usuários. O suporte reclamou que apareceram
> mais chamados, mas isso é detalhe. Os dados estão em
> `dados/chamados/s2/experimento.csv` (uma linha por visita: `grupo`, `converteu` e
> `reclamou` — a nossa **métrica de proteção**, quem abriu chamado no suporte).

**Está resolvido quando:** você confere a métrica primária (conversão sobe, significativo)
**e** a de proteção (as reclamações **também** sobem, significativo) e conclui que **não dá
para subir** com o guardrail estourado — `entregar("s2", subir=False, p_conversao=..., p_guardrail=...)`.

## Como resolver

1. Rode o arquivo como veio: `make rodar f=chamados/s2.py`
2. Teste a conversão (A x B): a alta é significativa?
3. Agora teste a métrica de proteção `reclamou` (A x B): ela piorou de forma significativa?
4. A regra do teste A/B: não sobe se um **guardrail** estourou. Corrija a conclusão no
   `chamados/s2.py` e rode de novo.
5. Confira: `make conferir c=s2`
