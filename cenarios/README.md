# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o arquivo do aluno, com a conclusão ingênua: o `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor é `liga/cenarios.py` (Python, no container do Jupyter), o mesmo desenho do
`jornada_dados_modelagem_ds` e do `jornada_dados_ml`. Um pré-requisito que falta vira
`Recusa("o que fazer")`. O estado fica em `.cenarios.json` e `chamados/`, e os dados do problema
em `dados/chamados/<c>/` — todos fora do git.

## Como o aluno entrega a conclusão

Cada chamado é uma **análise**: o aluno lê os dados que o `abrir()` criou, corrige o
`chamados/<c>.py` e, no fim do arquivo, grava a conclusão com `entregar("<c>", ...)`. O
`conferir(aberto_em)` lê essa entrega (que precisa ter sido gravada **depois** de abrir o chamado),
**refaz a conta** a partir dos dados do problema e compara, com tolerância.

## As regras

* **Nenhum atalho resolve.** `make gabarito`, `make carregar` e `make recomecar` não fecham
  chamado: o problema fica numa pasta que o chamado cria.
* **Só vale com o chamado aberto:** o `conferir` recusa quando o chamado não está aberto, e a
  entrega precisa ser posterior à abertura.
* **A conferência refaz a conta:** o `j1` recalcula a mediana da semana, o `j2` refaz o teste de
  proporções, o `j3` refaz o intervalo de confiança da taxa.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de moedas.** O relógio, o preço das dicas e as moedas são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| `j1` | "O ticket médio subiu, ou foi um cliente só?" | poucos pedidos gigantes puxam a média; a mediana não mudou | o aluno conclui que o ticket típico não subiu, com a mediana da semana certa |
| `j2` | "Trocamos o banner pela versão A?" | 12,5% x 10% com amostra pequena: a diferença cabe no acaso | o teste de proporções dá p > 0,05 e o aluno conclui inconclusivo |
| `j3` | "O Acre converte 25%, foco lá?" | 25% de 8 visitas: o intervalo de confiança é enorme | o IC da taxa do AC abraça a taxa geral e o aluno conclui que não é confiável |

E reprova quem resolve pela metade: concluir pela média/pela taxa crua, ou gravar a conclusão certa
com uma conta errada (mediana, p-valor ou intervalo que não batem com os dados).

## Os três do Pleno e os três do Sênior

**Ainda não chegaram** (entrega 2). Quando chegarem, entram como `cenarios/p1`..`p3` e
`cenarios/s1`..`s3`, no mesmo formato acima, e o `make cenarios` passa a listá-los.

## Testar

```bash
make testar-cenarios            # abre, reprova, roda o arquivo como veio, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

Com `s=PASTA`, cada `PASTA/<c>.errada*.py` roda antes da solução, e a conferência tem que recusá-la.
O teste guarda e devolve o estado do aluno, e falha se o desfazer deixar sobra em `dados/chamados/`.
