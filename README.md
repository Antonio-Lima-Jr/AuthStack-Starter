# AuthStack Starter

Boilerplate SaaS fullstack com Angular, FastAPI, PostgreSQL, Keycloak e Nginx.

O foco do projeto é entregar uma base reaproveitável para aplicações web com:

- autenticação pelo backend: `Angular -> FastAPI -> Keycloak`;
- sessão stateful no FastAPI;
- cookie HTTP-only com identificador opaco de sessão;
- tokens OIDC/JWT protegidos no backend;
- RBAC mínimo com roles e permissões;
- auditoria básica;
- módulo `tasks` como exemplo substituível de CRUD protegido.

## Stack

- Backend: Python, FastAPI, SQLAlchemy, Alembic, Pydantic, Pytest.
- Frontend: Angular moderno com componentes standalone, signals e guards.
- Infra local: Docker Compose, PostgreSQL, Keycloak, Nginx.

## Serviços

```bash
docker compose -f docker/docker-compose.yml up --build
```

URLs locais:

- App: `http://localhost/`
- API: `http://localhost/api/v1`
- Swagger: `http://localhost/api/v1/docs`
- Keycloak: `http://localhost/auth/`

Usuário de desenvolvimento:

```text
username: admin
password: admin123
role: ADMIN
```

## Autenticação

O frontend nunca acessa o Keycloak diretamente e nunca recebe tokens.

Fluxo:

```text
Angular -> FastAPI -> Keycloak
```

Após login, o navegador recebe somente:

```text
authstack_session_id=<id-opaco>
```

Esse cookie é HTTP-only. Access token, refresh token e id token ficam no backend,
criptografados antes da persistência.

## Módulos

- `auth`: login, sessão, refresh, logout e usuário autenticado.
- `users`: usuário local sincronizado do Keycloak.
- `roles`: base de roles e permissões.
- `audit`: eventos de segurança e ações sensíveis.
- `tasks`: exemplo genérico de CRUD protegido.

O módulo `tasks` existe apenas para demonstrar como criar uma feature autenticada
com autorização e auditoria. Ele pode ser removido ou substituído pelo domínio da
sua aplicação.

## Variáveis principais

Veja `docker/.env.example`.

Valores default do template:

```env
APP_NAME=AuthStack Starter
COMPOSE_PROJECT_NAME=authstack_starter
POSTGRES_DB=authstack
POSTGRES_USER=authstack_user
KEYCLOAK_REALM=authstack
KEYCLOAK_CLIENT_ID=authstack-backend
AUTH_SESSION_COOKIE_NAME=authstack_session_id
```

## Comandos úteis

Backend:

```bash
cd backend
pytest
ruff check .
ruff format --check .
mypy app
alembic current
```

Frontend:

```bash
cd frontend
npm test
npm run build
```

Docker:

```bash
docker compose -f docker/docker-compose.yml config
```
