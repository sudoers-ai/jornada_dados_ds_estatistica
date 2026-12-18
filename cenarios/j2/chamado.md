# Trocamos o banner pela versão A?

**De:** Marina, do Marketing

> Testei dois banners por alguns dias. A **versão A** converteu 12,5% e a **B**
> 10%. A A é melhor, certo? Quero trocar tudo pra A hoje. Os dados do teste
> estão em `dados/chamados/j2/campanhas.csv` (uma linha por visita).

**Está resolvido quando:** você mostra que, com essa amostra, a diferença
**não é significativa** (o teste de proporções dá p > 0,05) e grava a conclusão
com `entregar("j2", a_vence=False, p_valor=...)`.

## Como resolver

1. Rode o arquivo como veio: `make rodar f=chamados/j2.py`
2. Conte conversões e visitas de cada grupo. São muitas visitas?
3. Faça um teste de duas proporções (qui-quadrado) e olhe o p-valor.
4. Corrija a conclusão no `chamados/j2.py` e rode de novo.
5. Confira: `make conferir c=j2`
