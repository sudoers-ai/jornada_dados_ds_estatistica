# Deu positivo em uma de vinte métricas

**De:** Bruno, de Produto

> Rodamos o teste A/B do app novo e eu olhei **20 métricas** de uma vez (tempo no
> site, páginas vistas, itens no carrinho...). Dezenove não deram nada, mas uma —
> **cliques no rodapé** — ficou significativa (p = 0,02)! Então o app novo melhora
> essa métrica, certo? Quero anunciar. Os dados estão em
> `dados/chamados/p1/metricas.csv` (uma linha por visitante, o grupo e as 20 métricas).

**Está resolvido quando:** você mostra que, testando **20 métricas a 5%**, achar
**uma** significativa é o esperado só pelo acaso (nenhuma sobrevive a uma correção para
comparações múltiplas) e grava a conclusão com
`entregar("p1", achado_real=False, n_significativos=..., n_apos_correcao=...)`.

## Como resolver

1. Rode o arquivo como veio: `make rodar f=chamados/p1.py`
2. Faça o teste (A x B) em **cada uma** das 20 métricas e conte quantas dão p < 0,05.
3. Quantos falsos positivos se espera ao testar 20 métricas a 5%? Aplique uma correção
   (Bonferroni: exija p < 0,05/20) e veja quantas sobram.
4. Corrija a conclusão no `chamados/p1.py` e rode de novo.
5. Confira: `make conferir c=p1`
