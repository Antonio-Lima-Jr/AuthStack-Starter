# Checklist de comandos

Use conforme os arquivos existirem no projeto.

## Docker

```bash
docker compose -f docker/docker-compose.yml config
docker compose -f docker/docker-compose.yml up --build
docker compose -f docker/docker-compose.yml -f docker/docker-compose.debug.yml up --build backend
docker compose -f docker/docker-compose.yml down
```

## Backend

```bash
cd backend
pytest
ruff check .
ruff format --check .
mypy app
alembic current
alembic upgrade head
```

## Frontend

```bash
cd frontend
npm install
npm test
npm run lint
npm run build
```

## Verificações úteis

```bash
git status --short
git diff
git diff --stat
```
