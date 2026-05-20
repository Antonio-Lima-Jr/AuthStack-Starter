#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
DEBUG_COMPOSE="${REPO_ROOT}/docker/docker-compose.debug.yml"

if [ ! -f "${DEBUG_COMPOSE}" ]; then
  echo "Arquivo docker/docker-compose.debug.yml ainda nao existe."
  echo "Crie o override de debug antes de usar este script."
  exit 1
fi

cd "${REPO_ROOT}/docker"
docker compose -f docker-compose.yml -f docker-compose.debug.yml up --build
