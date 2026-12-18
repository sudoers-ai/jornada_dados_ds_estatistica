# carga — do universo da Liga aos dados da disciplina

> Para quem mantém o repositório. O aluno só roda `make subir` (ou `make carregar`).

A disciplina não tem banco de dados: os dados são arquivos em `dados/` (fora do
git), gerados do universo canônico da Liga Sudoers.

- `carregar.sh` — chama `python -m liga.dados`, que escreve `dados/*.csv`.
- O gerador fica em `gerador/estatistica.py`: usa `gerador/liga_sudoers_gen.py`
  (o mesmo gerador e a mesma semente dos repositórios de NoSQL e de Modelagem) e **planta**
  o efeito verdadeiro de cada etapa. A conferência compara a conclusão do aluno com esse efeito.

Tudo é determinístico: a data de referência é fixa (01/09/2026), a semente é 42, e nada
baixa da internet em tempo de execução. Gerar duas vezes dá exatamente os mesmos arquivos.
