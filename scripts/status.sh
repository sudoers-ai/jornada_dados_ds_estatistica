#!/usr/bin/env bash
# Onde eu parei? Mostra o container e o placar da trilha.
set -uo pipefail
docker compose ps -a --format 'table {{.Name}}\t{{.Service}}\t{{.Status}}'
if [ "$(docker inspect -f '{{.State.Health.Status}}' ds_estatistica_jupyter 2>/dev/null)" = "healthy" ]; then
  docker compose exec -T jupyter python -W ignore::RuntimeWarning -m liga.progresso
else
  echo; echo "  O container nao esta pronto. Rode: make subir"; echo
fi
