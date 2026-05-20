# Tasks 03 — Backend FastAPI Base

## Objetivo

Executar a Spec 03 e criar o backend FastAPI mínimo funcional.

---

## Task 01 — Configurar `pyproject.toml`

Adicionar dependências base e dependências de desenvolvimento.

### Conceito de pronto

- `pyproject.toml` existe.
- FastAPI, Uvicorn, Pydantic Settings, SQLAlchemy, Psycopg, Alembic, pytest e debugpy estão previstos.
- Dependências instalam no container.

---

## Task 02 — Implementar `core/config.py`

Criar classe `Settings`.

### Conceito de pronto

- Configurações são lidas por variáveis de ambiente.
- Existe propriedade `database_url`.
- Backend não depende de arquivo `.env` local.

---

## Task 03 — Implementar `main.py`

Criar app FastAPI com factory `create_app`.

### Conceito de pronto

- `app = create_app()` existe.
- `/health` responde.
- `/api/health` responde.
- `/api/info` responde.
- `/api/docs` abre Swagger.

---

## Task 04 — Configurar CORS inicial

Adicionar middleware CORS.

### Conceito de pronto

- CORS não bloqueia desenvolvimento local.
- Configuração pode ser endurecida futuramente.

---

## Task 05 — Criar arquivos core placeholders

Criar ou revisar:

```text
database.py
security.py
keycloak.py
permissions.py
audit.py
exceptions.py
```

### Conceito de pronto

- Arquivos existem.
- Possuem responsabilidades documentadas.
- Não implementam regras complexas ainda.

---

## Task 06 — Criar routers placeholder dos módulos

Criar router placeholder nos módulos principais.

### Conceito de pronto

- Módulos possuem `router.py`.
- Routers seguem prefixo `/api/<modulo>`.
- Podem ter endpoint `/health`.

---

## Task 07 — Registrar routers no app

Incluir routers no `main.py` quando aplicável.

### Conceito de pronto

- Endpoints dos módulos aparecem no Swagger.
- Nenhuma regra de negócio real é implementada.

---

## Task 08 — Criar testes de health

Criar:

```text
backend/tests/test_health.py
```

### Conceito de pronto

- Testes validam `/health`.
- Testes validam `/api/health`.
- Testes validam `/api/info`.

---

## Task 09 — Validar backend no Docker

Rodar:

```bash
cd docker
docker compose up --build backend
```

### Conceito de pronto

- Backend sobe no container.
- Uvicorn carrega `app.main:app`.
- Endpoint `/api/health` funciona.

---

## Task 10 — Validar backend em debug

Rodar:

```bash
cd docker
docker compose --profile debug up --build backend-debug
```

### Conceito de pronto

- `debugpy` aguarda conexão.
- VS Code anexa na porta `5678`.
- Breakpoints funcionam em arquivos do backend.
