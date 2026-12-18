**Dica 1: onde olhar.** Não olhe só a métrica que deu positivo. Faça o teste (A x B)
em **todas** as 20 e conte quantas dão p < 0,05. Um laço resolve:

```python
metricas = [c for c in df.columns if c != "grupo"]
```
