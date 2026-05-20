#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"

echo "Isto vai parar o ambiente local e remover volumes do Docker Compose."
printf "Digite RESET para confirmar: "
read -r CONFIRMATION

if [ "${CONFIRMATION}" != "RESET" ]; then
  echo "Operacao cancelada."
  exit 1
fi

cd "${REPO_ROOT}/docker"
docker compose -f docker-compose.yml down --volumes --remove-orphans
