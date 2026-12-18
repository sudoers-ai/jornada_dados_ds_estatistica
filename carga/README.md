# carga — do universo da Liga aos dados da disciplina

> Para quem mantém o repositório. O aluno só roda `make subir` (ou `make carregar`).

A disciplina não tem banco de dados: os dados são arquivos em `dados/` (fora do
git), lidos do **momento** da Liga Sudoers (a foto da loja, ex. `v1-padrao-2026-09`).

- `carregar.sh` — chama `python -m liga.dados`, que escreve `dados/*.csv`.
- O núcleo (pessoas e pedidos da Liga) vem do momento (`liga/momento.py`), lido do
  volume entregue pelo serviço `liga-dados`; sem o volume, é regenerado pelo gerador
  canônico embutido (`gerador/liga_sudoers_gen.py`) com a mesma semente — bytes idênticos.
- A **extensão** fica em `gerador/extensao_estatistica.py`: lê o núcleo do momento,
  **sem alterar uma linha dele**, e **planta** o efeito verdadeiro de cada etapa.
  A conferência compara a conclusão do aluno com esse efeito.

Tudo é determinístico: a data de referência é fixa (01/09/2026), a semente é 42, e nada
baixa da internet em tempo de execução. Gerar duas vezes dá exatamente os mesmos arquivos.
