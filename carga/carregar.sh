#!/usr/bin/env bash
# Gera os dados da disciplina em dados/ (deterministico: mesma semente, mesmos dados).
#   carregar.sh            gera se faltar
#   carregar.sh --limpar   apaga e gera de novo
set -euo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; C="\033[90m"; F="\033[0m"

if [ "${1:-}" = "--limpar" ]; then
  echo -e "  ${C}apagando dados/ ...${F}"
  rm -rf dados
fi

python -c "from liga.dados import gerar; [print('  escrito: dados/%s.csv' % n) for n in gerar()]"
echo -e "  ${V}✅ Dados gerados em dados/${F}"
