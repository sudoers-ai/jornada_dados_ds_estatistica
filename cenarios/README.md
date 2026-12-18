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
  proporções, o `j3` o intervalo de confiança; o `p1` conta os significativos e corrige, o `p2`
  recalcula o poder, o `p3` as médias; o `s1` ajusta por estado, o `s2` testa a primária e o
  guardrail, o `s3` refaz o teste no dado completo.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| `j1` | "O ticket médio subiu, ou foi um cliente só?" | poucos pedidos gigantes puxam a média; a mediana não mudou | o aluno conclui que o ticket típico não subiu, com a mediana da semana certa |
| `j2` | "Trocamos o banner pela versão A?" | 12,5% x 10% com amostra pequena: a diferença cabe no acaso | o teste de proporções dá p > 0,05 e o aluno conclui inconclusivo |
| `j3` | "O Acre converte 25%, foco lá?" | 25% de 8 visitas: o intervalo de confiança é enorme | o IC da taxa do AC abraça a taxa geral e o aluno conclui que não é confiável |

E reprova quem resolve pela metade: concluir pela média/pela taxa crua, ou gravar a conclusão certa
com uma conta errada (mediana, p-valor ou intervalo que não batem com os dados).

## Os três do Pleno

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| `p1` | "Deu positivo em uma de vinte métricas" | 20 métricas sem efeito: a 5% espera-se ~1 significativa por acaso | o aluno conta 1 significativa, nenhuma após Bonferroni, e conclui que não há achado real |
| `p2` | "O teste quase deu, o e-mail não funciona?" | efeito real de 6 pontos, mas 250/grupo dão pouco poder | o aluno mostra o poder baixo e o n para 80%, e conclui inconclusivo (não "sem efeito") |
| `p3` | "A pesquisa deu satisfação 7,4" | quem respondeu é mais satisfeito que a base: viés de não resposta | o aluno compara respondentes x base inteira e conclui que a pesquisa superestima |

## Os três do Sênior

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| `s1` | "O desconto ajuda em todo estado e piora no total" | o cupom foi dado ao estado que converte pouco: paradoxo de Simpson | o aluno ajusta por estado, mostra o efeito positivo e conclui que o cupom ajuda |
| `s2` | "O checkout novo converte mais, sobe pra todo mundo?" | a primária sobe, mas o guardrail (reclamações) também estoura | o aluno testa as duas métricas e conclui que não dá para subir |
| `s3` | "Parei o teste quando deu significativo" | A e B iguais: espiar e parar na hora infla o falso positivo | o aluno refaz no dado completo (p > 0,05) e conclui que a vitória foi artefato de parar cedo |

## Testar

```bash
make testar-cenarios            # abre, reprova, roda o arquivo como veio, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

Com `s=PASTA`, cada `PASTA/<c>.errada*.py` roda antes da solução, e a conferência tem que recusá-la.
O teste guarda e devolve o estado do aluno, e falha se o desfazer deixar sobra em `dados/chamados/`.
