# AGENTS.md — AuthStack Starter

Este repositório é um boilerplate SaaS fullstack com Angular, FastAPI,
PostgreSQL, Keycloak e Nginx.

## Arquitetura obrigatória

1. O backend FastAPI é a fonte da verdade para autenticação e autorização.
2. O frontend Angular nunca acessa Keycloak diretamente.
3. O fluxo de autenticação é sempre `Angular -> FastAPI -> Keycloak`.
4. O navegador recebe apenas cookie HTTP-only com identificador opaco de sessão.
5. Access token, refresh token e id token ficam somente no backend.
6. Autorização sensível acontece sempre no backend.
7. O frontend pode esconder elementos por permissão, mas isso nunca substitui RBAC no backend.
8. Ações sensíveis devem registrar auditoria.
9. Não versionar segredos reais.

## Backend

Estrutura principal:

```text
backend/app/
  core/
    config.py
    database.py
    keycloak.py
    permissions.py
    audit.py
    security.py
    exceptions.py
  modules/
    auth/
    users/
    roles/
    audit/
    tasks/
  migrations/
```

Regras:

- `router.py`: HTTP, dependências, status codes e DTOs.
- `service.py`: regra de negócio.
- `repository.py`: persistência.
- `schemas.py`: Pydantic.
- `models.py`: SQLAlchemy.
- Não colocar regra de negócio em router.

## Frontend

Estrutura principal:

```text
frontend/src/app/
  core/
    auth/
    guards/
    interceptors/
    services/
  shared/
  modules/
    login/
    dashboard/
    tasks/
```

Regras:

- Use Angular moderno, componentes standalone, `OnPush`, `signals`, `computed()` e `inject()`.
- Use Reactive Forms para formulários.
- Use lazy loading em rotas de features.
- Use control flow moderno: `@if`, `@for`, `@switch`.
- Não usar `localStorage`, `sessionStorage` ou `document.cookie` para tokens.
- Chamadas autenticadas devem usar `withCredentials`.

## Validação esperada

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

## Pronto

Uma alteração está pronta quando:

- mantém `Angular -> FastAPI -> Keycloak`;
- não expõe tokens ao frontend;
- aplica autorização no backend;
- registra auditoria para ações sensíveis;
- atualiza testes quando aplicável;
- não introduz segredos;
- remove acoplamentos de domínio desnecessários do boilerplate.
