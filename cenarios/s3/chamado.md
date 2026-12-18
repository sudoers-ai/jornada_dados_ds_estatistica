# Parei o teste quando deu significativo. Declaro o B vencedor?

**De:** Marina, do Marketing

> Rodei o teste A/B do banner e fiquei acompanhando **todo dia**. No **4º dia** o B estava
> ganhando com **p = 0,01**, parei na hora e declarei o B vencedor! Posso subir o B?
> Guardei o acompanhamento diário em `dados/chamados/s3/visitas.csv` (uma linha por visita:
> `grupo`, `converteu` e o `dia` em que ela aconteceu). O teste estava planejado para 14 dias.

**Está resolvido quando:** você mostra que **parar na hora em que deu significativo**
infla o falso positivo — no dado **completo** (os 14 dias) não há diferença (p > 0,05) — e
grava `entregar("s3", vencedor_real=False, p_final=..., dia_parada=4, p_na_parada=...)`.

## Como resolver

1. Rode o arquivo como veio: `make rodar f=chamados/s3.py`
2. Refaça o teste com **todos os 14 dias**. O p final passa de 0,05?
3. Refaça também olhando só até o 4º dia (quando ele parou). Era mesmo < 0,05?
4. Conclua que o "vencedor" veio de **espiar antes da hora**. Corrija o `chamados/s3.py` e rode de novo.
5. Confira: `make conferir c=s3`
