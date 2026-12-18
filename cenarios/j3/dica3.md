**Dica 3: como resolver.** Um intervalo de confiança simples (aproximação normal)
para a proporção do AC:

```python
ac = df[df["estado"] == "AC"]["converteu"]
p, n = ac.mean(), len(ac)
se = (p * (1 - p) / n) ** 0.5
lo, hi = max(0, p - 1.96 * se), min(1, p + 1.96 * se)
geral = df["converteu"].mean()
entregar("j3", confiavel=False, ic_baixo=float(lo), ic_alto=float(hi))
```

O intervalo vai de perto de 0 até mais de 50% e abraça a taxa geral: o AC não é
comprovadamente diferente. Precisa de mais visitas.
