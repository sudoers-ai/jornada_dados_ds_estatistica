**Dica 3: como resolver.** Compare o p da parada com o p do dado completo:

```python
import numpy as np
from scipy import stats
def p(df):
    t = df.groupby("grupo")["converteu"].agg(["sum", "count"])
    a, b = t.loc["A"], t.loc["B"]
    tab = np.array([[a["sum"], a["count"]-a["sum"]], [b["sum"], b["count"]-b["sum"]]])
    return float(stats.chi2_contingency(tab, correction=False).pvalue)
p_final = p(df)                 # 14 dias
p4 = p(df[df["dia"] <= 4])      # onde ele parou
entregar("s3", vencedor_real=False, p_final=p_final, dia_parada=4, p_na_parada=p4)
```

No completo não há diferença: a "vitória" foi artefato de parar no melhor dia. O certo é
fixar o tamanho da amostra (ou usar um teste sequencial) antes de começar.
