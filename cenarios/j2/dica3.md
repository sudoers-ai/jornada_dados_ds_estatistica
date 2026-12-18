**Dica 3: como resolver.** Monte a tabela de contingência e rode o qui-quadrado:

```python
from scipy import stats
import numpy as np
tab = df.groupby("grupo")["converteu"].agg(["sum", "count"])
a, b = tab.loc["A"], tab.loc["B"]
tabela = np.array([[a["sum"], a["count"]-a["sum"]], [b["sum"], b["count"]-b["sum"]]])
p = stats.chi2_contingency(tabela, correction=False).pvalue
entregar("j2", a_vence=False, p_valor=float(p))
```

p bem acima de 0,05: não dá para afirmar que A é melhor. Precisa de mais dados.
