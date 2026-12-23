# 📊 Liga Sudoers — Estatística Aplicada e Pensamento Experimental

> 🗺️ **Na Jornada, este curso é «A vitória que pode ser sorte».** Você aprende a separar efeito de acaso, da amostra ao teste A/B, com o cuidado que evita a conclusão cara e errada.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ds_estatistica) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**.
> Repositório **autocontido**: não depende de nenhum outro. Você só precisa de Docker e `make`.
> Disciplina **leve**: roda folgado numa máquina de 8 GB.

Você é cientista de dados na Liga Sudoers. O botão novo da loja "aumentou as vendas em 8%".
Aumentou mesmo, ou foi sorte? Esta disciplina ensina a separar **efeito de acaso** — da amostra
ao teste A/B, com o cuidado que evita as conclusões erradas que custam caro.

O truque desta disciplina: **o efeito verdadeiro é plantado nos dados**. Como o repositório sabe a
resposta certa, a conferência compara a **sua conclusão** com o efeito real, com tolerância — não
basta rodar a célula, a conta tem que dar no que foi plantado. Por isso cada etapa tem uma célula
**✋ Sua vez**: a análise principal é você quem faz. Quem já concluiu uma etapa antes continua com ela concluída.

---

## 🎯 O que você vai aprender

| Conceito | A pergunta que ele responde |
|---|---|
| **Amostragem** | "Quanto uma amostra erra, e por quê?" |
| **Viés de seleção** | "Ouvi quem eu deveria ouvir?" |
| **Intervalo de confiança** | "Qual a faixa onde o valor real está?" |
| **Testes e pressupostos** | "Qual teste serve para esta pergunta?" |
| **Poder e efeito** | "Quantos dados preciso para enxergar o efeito?" |
| **Comparações múltiplas** | "Olhei métricas demais?" |
| **Regressão** | "O que explica o valor, e quanto cada coisa pesa?" |
| **Teste A/B** | "O efeito é real ou foi sorte?" |
| **Espiar antes da hora** | "Posso parar o teste quando der certo?" |
| **Correlação × causa** | "Esta relação é causa, ou um confundidor?" |

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`**
* [ ] ~2 GB de RAM livres e ~3 GB de disco (as imagens da família baixam uma vez)
* [ ] Um navegador

> **Você não precisa instalar Python, Jupyter, pandas, SciPy nem statsmodels.** Tudo roda num container.

### 🪟 Estou no Windows (a maioria da turma)

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** e depois volte para o passo
[3. Confira o terreno](#3-confira-o-terreno). **Todos os comandos são digitados no terminal do
Ubuntu (WSL)**, nunca no PowerShell.

### 🐧 Estou no Linux ou no Mac

| Sistema | Como instalar o `make` |
|---|---|
| Ubuntu / Debian | `sudo apt update && sudo apt install make` |
| Fedora | `sudo dnf install make` |
| Mac | `xcode-select --install` |

---

## ▶️ Começando em 5 minutos

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_estatistica.git
cd jornada_dados_ds_estatistica
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_ds_estatistica ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_ds_estatistica` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

### 2. Confira se você tem o `make`

```bash
make --version
```

### 3. Confira o terreno

```bash
make verificar
```

Todas as linhas com ✅. Porta ocupada? O próprio comando diz qual linha do `.env` trocar.

### 4. Instale as imagens e suba o ambiente

```bash
make instalar   # baixa as imagens da Liga (uma vez) e o momento dos dados
make subir      # sobe o JupyterLab e prepara os dados
```

Na primeira vez, `make instalar` baixa as imagens da família 2027.1 (alguns minutos). Depois, `make subir` traz o momento da Liga e prepara os dados (segundos). No fim, o endereço do JupyterLab.

### 5. Abra o JupyterLab

| Serviço | Endereço | O que você deve ver |
|---|---|---|
| **JupyterLab** | http://localhost:9201 | a pasta `notebooks`, com nove notebooks |

### 6. Confira o seu placar

```bash
make progresso
```

Tudo "a fazer". Ao longo da trilha ele vai ficando verde.

---

## 📦 Imagens da Liga: instalar e atualizar

Esta disciplina usa as imagens da **família 2027.1** da Liga (o JupyterLab e os dados já prontos) e um **momento** dos dados — a foto da loja em `v1-padrao-2026-09`, a mesma em todos os cursos. As versões ficam em `liga.versao` e não mudam no meio do curso.

| Comando | O que faz |
|---|---|
| `make instalar` | baixa as imagens da família e o momento dos dados (uma vez) |
| `make subir` | sobe o JupyterLab e prepara os dados do momento |
| `make atualizar` | troca para uma versão nova (recusa se houver chamado aberto) |
| `make restaurar-momento` | volta os dados ao momento original |
| `make conferir-momento` | confere que os dados são os do momento instalado |

> Você fica na versão que instalou. Um `git pull` **não** troca a sua versão sozinho: só `make atualizar` troca, e avisa antes.

---

## 🗺️ A trilha

Leia o **roteiro**, depois abra o **notebook**. Siga na ordem: cada etapa usa a anterior.

| # | Etapa (roteiro) | Notebook | A prova |
|---|---|---|---|
| 1 | [A amostra](./trilha/01_a_amostra/README.md) | `01_a_amostra` | `make conferir e=1` |
| 2 | [A amostra enviesada](./trilha/02_amostra_enviesada/README.md) | `02_amostra_enviesada` | `make conferir e=2` |
| 3 | [Intervalo de confiança](./trilha/03_intervalo_de_confianca/README.md) | `03_intervalo_de_confianca` | `make conferir e=3` |
| 4 | [Testes e pressupostos](./trilha/04_testes_e_pressupostos/README.md) | `04_testes_e_pressupostos` | `make conferir e=4` |
| 5 | [Efeito, poder e comparações múltiplas](./trilha/05_efeito_e_poder/README.md) | `05_efeito_e_poder` | `make conferir e=5` |
| 6 | [Regressão](./trilha/06_regressao/README.md) | `06_regressao` | `make conferir e=6` |
| 7 | [O teste A/B](./trilha/07_teste_ab/README.md) | `07_teste_ab` | `make conferir e=7` |
| 8 | [Espiar antes da hora](./trilha/08_espiar_antes_da_hora/README.md) | `08_espiar_antes_da_hora` | `make conferir e=8` |
| 9 | [Correlação e causa](./trilha/09_correlacao_e_causa/README.md) | `09_correlacao_e_causa` | `make conferir e=9` |

Tempo estimado: de 4 a 5 horas. O ambiente guarda o seu progresso entre uma aula e outra.

---

## 🧭 Onde eu parei? Fiz certo?

```bash
make status          # o container e o placar: onde eu parei?
make conferir e=4    # a etapa 4, item por item: fiz certo?
make conferir        # todas
make recomecar       # apaga as suas conclusões para refazer do zero
```

---

## 🚨 Chamados do dia a dia

Depois da trilha, vem o trabalho de verdade: alguém da empresa abre um chamado, e o problema
aparece **no seu ambiente**. São 9 chamados em três níveis: 🟢 Júnior (`j1` a `j3`),
🟡 Pleno (`p1` a `p3`) e 🔴 Sênior (`s1` a `s3`). Comece pelos do Júnior e suba de nível.

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados: abertos, resolvidos e as dicas vistas |
| `make cenario c=j1` | abre o chamado `j1`: cria o problema e mostra o pedido |
| `make rodar f=chamados/j1.py` | roda o seu arquivo do chamado, no mesmo container dos notebooks |
| `make dica c=j1` | a próxima dica (são 3: onde olhar, o que está errado, como resolver) |
| `make conferir c=j1` | resolveu? sem estragar o resto? |
| `make cenario c=0` | desfaz os chamados abertos (os seus arquivos ficam) |

> Quem é da Liga Sudoers abre os chamados pela **Jornada**, na tela **Meu trabalho**. Lá o chamado
> tem relógio, cada dica mostra o preço antes de abrir e cada chamado resolvido vale tokens de conhecimento da Liga.

Para quem mantém o repositório: [como os chamados são feitos](./cenarios/README.md).

---

## 🗂️ Estrutura do projeto

```text
trilha/        o roteiro passo a passo de cada etapa
notebooks/     um notebook por etapa
liga/          o código da disciplina (dados, simulações, experimento, conferência)
gerador/       o universo da Liga Sudoers e a extensão de estatística (efeito plantado)
carga/         gera os dados em dados/
cenarios/      os chamados do dia a dia
docs/          material de apoio        desafios/  Júnior, Pleno e Sênior
```

---

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos sobre regressão, correlação e vieses nos dados.

**Regressão linear**

- [Regressão Linear: o modelo mais simples de todos](https://www.youtube.com/shorts/Xr8maR6dN74)
- [Regressão Linear: e se os dados não forem lineares?](https://www.youtube.com/shorts/NIags87SazU)
- [House Prices: entendendo a distribuição dos dados](https://www.youtube.com/shorts/rF3FS_5lBWg)
- [Ajuste do Modelo Linear: RMSE e R²](https://www.youtube.com/shorts/iffnypx46Lo)
- [Regressão na prática: consumo de energia (código)](https://www.youtube.com/shorts/3nsip2lLkR4)
- [Quando a Regressão Linear NÃO funciona](https://www.youtube.com/shorts/ROlHHzoNxzU)
- [Mínimos Quadrados: a reta que minimiza o erro](https://www.youtube.com/shorts/v5_YwGYgZyw)
- [Regressão Linear: 3 Limitações que Quebram o seu Modelo](https://www.youtube.com/shorts/ED_7JidBIZg)
- [Regressão Linear na prática: prevendo custos médicos](https://www.youtube.com/shorts/AcSMmpcDZQA)
- [Mínimos Quadrados: como o Modelo Linear aprende](https://www.youtube.com/shorts/KgAh7O0o8WE)
- [Regressão Linear no dia a dia: preço, vendas e consumo](https://www.youtube.com/shorts/yuvMQiV84wg)

**Correlação**

- [Correlação: quanto mais próximo de 1, mais forte](https://www.youtube.com/shorts/--VqBkeOmCg)

**Estatística e vieses**

- [Análise Estatística  Reduzindo Ignorância, Revelando o Futuro](https://www.youtube.com/shorts/HFWOvWpJG7I)
- [Como os Vieses Afetam Modelos Previsivos](https://www.youtube.com/shorts/KQkx6nQ5IAk)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas do [Curso do Data Science até o Machine Learning](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg), a base teórica desta disciplina, que não ficaram em nenhuma etapa da trilha.

**Estatística e análise exploratória**

- [Aula 01 - Por que Estatística é essencial na Ciência de Dados](https://www.youtube.com/watch?v=RhfRHeSh-7Q)
- [Aula 02 - Tipos de Dados](https://www.youtube.com/watch?v=vr0Ku2Bzgqg)
- [Aula 03 - A importância de saber usar os tipos de dados](https://www.youtube.com/watch?v=TOvULYGOGes)
- [Aula 07 - O que são Outliers?](https://www.youtube.com/watch?v=FJBTYt93YR4)
- [Aula 06 - Analise de Dados](https://www.youtube.com/watch?v=xxafVAQxHro)
- [Aula 09 - Fazendo EDA no Tintanic (Classificação)](https://www.youtube.com/watch?v=YSgRP76UBq8)

**Modelos e viés**

- [Aula 07 - Viês e Variância](https://www.youtube.com/watch?v=Wc5XE9vNK2o)

**A era da análise**

- [Capítulo 06 — A Era da Análise: Quando os Dados se Tornaram Território](https://medium.com/@aquino.vale/cap%C3%ADtulo-06-a-era-da-an%C3%A1lise-quando-os-dados-se-tornaram-territ%C3%B3rio-30b7c5f8585e) — artigo
<!-- videos:fim aprofundar -->

Deixe seu like e comentário nos vídeos do YouTube: isso ajuda e incentiva o trabalho do canal.

---

## 📚 Material de apoio

* [✅ Checklist do aluno](./docs/checklist.md)
* [🪟 Preparando o Windows](./docs/windows.md)
* [⌨️ Comandos](./docs/comandos.md)
* [📖 Glossário](./docs/glossario.md)
* [❓ FAQ](./docs/faq.md)
* [👩‍💻 Perfis](./docs/perfis.md)

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece em [trilha/01_a_amostra/README.md](./trilha/01_a_amostra/README.md)
