# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo `make` é um atalho para `docker compose`. Rode `make ajuda` para a lista completa.

## Ambiente
| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, porta e memória antes de subir |
| `make subir` | sobe o JupyterLab e gera os dados |
| `make carregar` | (re)gera os dados em `dados/` |
| `make status` | o container e o seu placar |
| `make derruba` | para o container (mantém tudo) |
| `make limpar` | apaga o ambiente (os notebooks ficam) |
| `make diagnostico` | junta tudo que o instrutor precisa para ajudar |

## Trilha
| Comando | O que faz |
|---|---|
| `make conferir e=3` | confere a etapa 3 |
| `make conferir` | confere todas |
| `make progresso` | o seu placar |
| `make gabarito e=3` | roda o notebook da etapa por você |
| `make recomecar` | apaga as suas conclusões |

## Chamados
| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados |
| `make cenario c=j1` | abre o chamado j1 |
| `make rodar f=chamados/j1.py` | roda o seu arquivo do chamado |
| `make dica c=j1` | a próxima dica |
| `make conferir c=j1` | confere o chamado |
| `make cenario c=0` | desfaz os chamados abertos |
