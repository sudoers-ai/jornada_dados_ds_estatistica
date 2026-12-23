# 🪟 Preparando o Windows (WSL2 + Docker)

> ⬅️ [README principal](../README.md)

A maioria da turma usa Windows. O jeito que funciona de verdade é o **WSL2** (um Ubuntu dentro do
Windows) com o **Docker Desktop**. **Todos os comandos desta disciplina são digitados no terminal do
Ubuntu (WSL)** — nunca no PowerShell nem no Prompt de Comando.

## 1. Instalar o WSL2

No **PowerShell como administrador** (só esta vez):

```powershell
wsl --install -d Ubuntu
```

Reinicie o computador se ele pedir. Na primeira vez, o Ubuntu pede um **usuário** e uma **senha** do
Linux (anote a senha: você vai usá-la em comandos `sudo`).

## 2. Instalar o Docker Desktop

Baixe em https://docs.docker.com/desktop/install/windows-install/ e instale. Em
**Settings → Resources → WSL Integration**, ligue a integração com o **Ubuntu**. O Docker Desktop
precisa estar **aberto** enquanto você trabalha.

## 3. Abrir o terminal do Ubuntu

Menu Iniciar → **Ubuntu**. É nesse terminal preto que tudo acontece. Confira:

```bash
docker --version
make --version
```

Se faltar o `make`:

```bash
sudo apt update && sudo apt install make
```

## 4. Baixar o repositório DENTRO do Linux

**Importante:** guarde o projeto na pasta do Linux (`~/jornada`), e **não** em `/mnt/c/...` (o disco do
Windows é lento e dá problema de permissão). Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_estatistica.git
cd jornada_dados_ds_estatistica
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

## 5. Seguir o README

Volte para o [README principal](../README.md), passo **3. Confira o terreno**:

```bash
make verificar
make subir
```

Abra o **http://localhost:9201** no navegador do Windows (o WSL compartilha o `localhost`).

## Problemas comuns

| O que aparece | O que fazer |
|---|---|
| `docker: command not found` | O Docker Desktop está aberto? A integração com o Ubuntu está ligada (passo 2)? |
| `permission denied` em arquivos | Você clonou em `~/jornada`, e não em `/mnt/c`? Refaça o passo 4. |
| `make: command not found` | `sudo apt install make` |
| a porta 9201 está ocupada | abra o `.env` e troque `PORTA_JUPYTER` |
