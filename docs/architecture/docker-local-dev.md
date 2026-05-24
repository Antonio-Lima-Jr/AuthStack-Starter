# Docker Local

O Compose principal fica em `docker/docker-compose.yml`.

Serviços:

- `nginx`
- `frontend`
- `backend`
- `postgres`
- `keycloak`

Validação:

```bash
docker compose -f docker/docker-compose.yml config
docker compose -f docker/docker-compose.yml up --build
```
