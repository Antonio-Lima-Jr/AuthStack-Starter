# Backend — AuthStack Starter

API FastAPI do boilerplate.

Responsabilidades:

- autenticar via Keycloak;
- gerenciar sessão local;
- proteger tokens antes da persistência;
- aplicar RBAC;
- registrar auditoria;
- expor o CRUD exemplo de `tasks`.

Comandos:

```bash
pytest
ruff check .
ruff format --check .
mypy app
alembic current
```
