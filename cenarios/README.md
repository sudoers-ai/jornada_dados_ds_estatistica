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
* **A conferência refaz a conta:** ela recalcula o resultado a partir dos dados do problema e
  compara com a sua entrega, com tolerância — não basta gravar a conclusão certa.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior

| | O chamado | Quem pediu |
|---|---|---|
| `j1` | "O ticket médio subiu, ou foi um cliente só?" | Eduardo, da Diretoria Comercial |
| `j2` | "Trocamos o banner pela versão A?" | Marina, do Marketing |
| `j3` | "O Acre converte 25%, foco lá?" | Eduardo, da Diretoria Comercial |

## Os três do Pleno

| | O chamado | Quem pediu |
|---|---|---|
| `p1` | "Deu positivo em uma de vinte métricas" | Bruno, de Produto |
| `p2` | "O teste quase deu, o e-mail não funciona?" | Marina, do Marketing |
| `p3` | "A pesquisa deu satisfação 7,4" | Carla, do Atendimento |

## Os três do Sênior

| | O chamado | Quem pediu |
|---|---|---|
| `s1` | "O desconto ajuda em todo estado e piora no total" | Rafaela, da Controladoria |
| `s2` | "O checkout novo converte mais, sobe pra todo mundo?" | Bruno, de Produto |
| `s3` | "Parei o teste quando deu significativo" | Marina, do Marketing |

## Testar

```bash
make testar-cenarios            # abre, reprova, roda o arquivo como veio, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

Com `s=PASTA`, cada `PASTA/<c>.errada*.py` roda antes da solução, e a conferência tem que recusá-la.
O teste guarda e devolve o estado do aluno, e falha se o desfazer deixar sobra em `dados/chamados/`.
