**Dica 3: como resolver.** Conte os pedidos acima de, digamos, R$ 10.000 e veja
quanto eles sozinhos somam. Depois conclua que o ticket típico não subiu:

```python
grandes = semana[semana["valor"] > 10000]
print("pedidos gigantes:", len(grandes), "somando R$", grandes["valor"].sum())
entregar("j1", subiu_de_verdade=False, mediana_semana=float(semana["valor"].median()))
```
