**Dica 3: como resolver.** Use `statsmodels` para o poder e para o tamanho de amostra:

```python
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize
h = proportion_effectsize(0.26, 0.20)
pot = NormalIndPower()
poder = pot.power(h, nobs1=250, alpha=0.05)
n_nec = pot.solve_power(h, power=0.80, alpha=0.05)
entregar("p2", sem_efeito=False, poder=float(poder), n_necessario=float(n_nec))
```

O poder é baixo e seriam precisos muito mais envios: o teste foi inconclusivo, não negativo.
