**Dica 3: como resolver.** Faça o mesmo teste de proporções nas duas métricas:

```python
import numpy as np
from scipy import stats
def p(df, col):
    t = df.groupby("grupo")[col].agg(["sum", "count"])
    a, b = t.loc["A"], t.loc["B"]
    tab = np.array([[a["sum"], a["count"]-a["sum"]], [b["sum"], b["count"]-b["sum"]]])
    return float(stats.chi2_contingency(tab, correction=False).pvalue)
entregar("s2", subir=False, p_conversao=p(df, "converteu"), p_guardrail=p(df, "reclamou"))
```

Conversão sobe, mas o guardrail também: não sobe. Investigue por que o checkout novo gera
mais chamados antes de pensar em subir.
