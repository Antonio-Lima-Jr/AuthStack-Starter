#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"

cd "${REPO_ROOT}/docker"
docker compose -f docker-compose.yml up -d --build

if [ -z "${NGINX_PORT:-}" ] && [ -f ".env" ]; then
  NGINX_PORT="$(grep -E '^NGINX_PORT=' .env | tail -n 1 | cut -d '=' -f 2-)"
fi

NGINX_PORT="${NGINX_PORT:-80}"
BASE_URL="http://localhost:${NGINX_PORT}"

echo
echo "Ambiente local iniciado em background."
echo
echo "Links acessiveis:"
echo "- Aplicacao via Nginx: ${BASE_URL}/"
echo "- Backend Swagger UI: ${BASE_URL}/api/v1/docs"
echo "- Backend OpenAPI JSON: ${BASE_URL}/api/v1/openapi.json"
echo "- Backend Healthcheck: ${BASE_URL}/api/v1/health"
echo "- Keycloak: ${BASE_URL}/auth/"
echo
echo "Logs:"
echo "- scripts/dev/logs.sh"
echo
echo "Parar ambiente:"
echo "- scripts/dev/stop.sh"
