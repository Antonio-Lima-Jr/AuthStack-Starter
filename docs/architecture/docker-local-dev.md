# Docker Local de Desenvolvimento

O ambiente local deve ser orquestrado a partir da pasta `docker/`.

## Arquivos

- `docker/docker-compose.yml`: Compose principal.
- `docker/docker-compose.debug.yml`: extensão para debug.
- `docker/.env`: variáveis reais locais, não versionadas.
- `docker/.env.example`: exemplo versionado.

## Serviços Previstos

- PostgreSQL.
- Keycloak.
- Backend FastAPI.
- Frontend Angular.
- Nginx.

Cada serviço deve declarar explicitamente suas variáveis em `environment`, mesmo
quando os valores vierem de `docker/.env`.
