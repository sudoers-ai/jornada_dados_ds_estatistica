**Dica 3: como resolver.** Compare o cupom **dentro de cada estado** e combine as
diferenças numa média ponderada pelo tamanho do estado (padronização):

```python
bruto = df[df.recebeu_cupom==1].converteu.mean() - df[df.recebeu_cupom==0].converteu.mean()
partes, pesos = [], []
for uf, g in df.groupby("estado"):
    d = g[g.recebeu_cupom==1].converteu.mean() - g[g.recebeu_cupom==0].converteu.mean()
    partes.append(d * len(g)); pesos.append(len(g))
ajustado = sum(partes) / sum(pesos)
entregar("s1", ajuda=True, efeito_bruto=float(bruto), efeito_ajustado=float(ajustado))
```

Ajustado dá positivo: o cupom ajuda. Não mate o cupom — mude a alocação dele.
