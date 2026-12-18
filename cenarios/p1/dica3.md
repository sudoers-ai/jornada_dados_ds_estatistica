**Dica 3: como resolver.** Corrija para comparações múltiplas. O jeito mais simples
é Bonferroni: só vale o que passar de `0,05 / 20`.

```python
from scipy import stats
a, b = df[df["grupo"] == "A"], df[df["grupo"] == "B"]
p = [stats.ttest_ind(a[m], b[m]).pvalue for m in metricas]
n_sig = sum(x < 0.05 for x in p)
n_corr = sum(x < 0.05 / len(metricas) for x in p)
entregar("p1", achado_real=False, n_significativos=n_sig, n_apos_correcao=n_corr)
```

Nenhuma sobrevive à correção: não há achado real.
