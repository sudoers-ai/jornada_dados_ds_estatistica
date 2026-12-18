**Dica 3: como resolver.** Compare as duas médias e mostre o tamanho do viés:

```python
m_resp = df[df["respondeu"] == 1]["satisfacao"].mean()
m_base = df["satisfacao"].mean()
print("respondentes %.2f  x  base inteira %.2f" % (m_resp, m_base))
entregar("p3", representa_todos=False, media_respondentes=float(m_resp), media_base=float(m_base))
```

A base inteira é bem menos satisfeita: a pesquisa superestima. Para um número confiável,
é preciso alcançar quem não respondeu.
