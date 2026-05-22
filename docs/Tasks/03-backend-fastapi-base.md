# Tasks 03 — Backend FastAPI Base

## Objetivo

Executar a [Spec 03 — Backend FastAPI Base](../specs/03-backend-fastapi-base.md) e criar o backend FastAPI mínimo funcional.

Esta etapa deve entregar uma API inicial, configurável por variáveis de ambiente, com health checks, OpenAPI, CORS de desenvolvimento, routers placeholder e testes mínimos.

Não implementar nesta spec:

- login real;
- autorização real;
- permissões complexas;
- regras de negócio dos módulos;
- persistência completa;
- integração real com Keycloak.

---

## Checklist de implementação

### Task 01 — Configurar `pyproject.toml`

- [x] Garantir que `backend/pyproject.toml` existe.
- [x] Ajustar nome e descrição do projeto conforme a Spec 03.
- [x] Manter `requires-python = ">=3.12"`.
- [x] Declarar dependência `fastapi`.
- [x] Declarar dependência `uvicorn[standard]`.
- [x] Declarar dependência `pydantic`.
- [x] Declarar dependência `pydantic-settings`.
- [x] Declarar dependência `sqlalchemy`.
- [x] Declarar dependência `psycopg[binary]`.
- [x] Declarar dependência `alembic`.
- [x] Declarar dependência `httpx` quando necessária para testes/cliente HTTP.
- [x] Declarar dependência `python-multipart`.
- [x] Declarar dependências de desenvolvimento `pytest` e `pytest-asyncio`.
- [x] Declarar dependências de desenvolvimento `ruff` e `mypy`.
- [x] Declarar dependência de desenvolvimento `debugpy`.
- [x] Configurar `tool.pytest.ini_options` com `testpaths = ["tests"]`.
- [x] Configurar `pythonpath = ["."]` para os testes encontrarem `app`.
- [x] Configurar `tool.ruff` para Python 3.12.
- [x] Manter configuração de `mypy` compatível com o estado inicial do backend.
- [x] Confirmar que as dependências instalam no container do backend.

### Task 02 — Implementar `backend/app/core/config.py`

- [x] Criar ou ajustar classe `Settings` usando `pydantic-settings`.
- [x] Ler configurações por variáveis de ambiente.
- [x] Não depender de arquivo `.env` local no backend.
- [x] Definir `app_env` com default `local`.
- [x] Definir `app_name` com default do PDV.
- [x] Definir `backend_host` e `backend_port`.
- [x] Definir variáveis de PostgreSQL: host, porta, database, usuário e senha.
- [x] Definir variáveis de Keycloak: host, porta, realm, client id e client secret placeholder.
- [x] Definir diretórios `backup_dir`, `log_dir` e `print_dir`.
- [x] Configurar `SettingsConfigDict(env_file=None, extra="ignore")`.
- [x] Criar propriedade `database_url`.
- [x] Garantir formato `postgresql+psycopg://...` em `database_url`.
- [x] Exportar instância `settings = Settings()`.
- [x] Não registrar secrets reais no código.

### Task 03 — Implementar `backend/app/main.py`

- [x] Criar função factory `create_app() -> FastAPI`.
- [x] Configurar `FastAPI` usando `settings.app_name`.
- [x] Configurar versão inicial `0.1.0`.
- [x] Configurar Swagger em `/api/docs`.
- [x] Configurar OpenAPI em `/api/openapi.json`.
- [x] Criar `app = create_app()`.
- [x] Implementar endpoint `GET /health`.
- [x] Implementar endpoint `GET /api/health`.
- [x] Implementar endpoint `GET /api/info`.
- [x] Fazer `/health` retornar `{"status": "ok"}`.
- [x] Fazer `/api/health` retornar `{"status": "ok"}`.
- [x] Fazer `/api/info` retornar pelo menos `app_name` e `app_env`.
- [x] Não implementar regra de negócio em `main.py`.

### Task 04 — Configurar CORS inicial

- [x] Adicionar `CORSMiddleware` no app.
- [x] Permitir origens de desenvolvimento local nesta etapa.
- [x] Permitir métodos necessários para desenvolvimento.
- [x] Permitir headers necessários para desenvolvimento.
- [x] Deixar claro no código que a configuração deve ser endurecida futuramente.
- [x] Não usar CORS como mecanismo de segurança/autorização.

### Task 05 — Criar ou revisar arquivos core placeholders

- [x] Revisar `backend/app/core/database.py`.
- [x] Documentar responsabilidade de conexão/engine/session em `database.py`.
- [x] Revisar `backend/app/core/security.py`.
- [x] Documentar responsabilidade de autenticação em `security.py`.
- [x] Revisar `backend/app/core/keycloak.py`.
- [x] Documentar que a integração Keycloak pertence ao backend.
- [x] Revisar `backend/app/core/permissions.py`.
- [x] Documentar responsabilidade de autorização backend em `permissions.py`.
- [x] Revisar `backend/app/core/audit.py`.
- [x] Documentar responsabilidade futura de auditoria em ações sensíveis.
- [x] Revisar `backend/app/core/exceptions.py`.
- [x] Criar exceções base do projeto em `exceptions.py` quando aplicável.
- [x] Não implementar regras complexas nesta etapa.
- [x] Não implementar login real nesta etapa.
- [x] Não implementar autorização real nesta etapa.

### Task 06 — Criar routers placeholder dos módulos

- [x] Garantir router placeholder para `auth`.
- [x] Garantir router placeholder para `users`.
- [x] Garantir router placeholder para `roles`.
- [x] Garantir router placeholder para `products`.
- [x] Garantir router placeholder para `inventory`.
- [x] Garantir router placeholder para `cash_register`.
- [x] Garantir router placeholder para `sales`.
- [x] Garantir router placeholder para `payments`.
- [x] Garantir router placeholder para `printing`.
- [x] Garantir router placeholder para `delivery`.
- [x] Garantir router placeholder para `customers`.
- [x] Garantir router placeholder para `containers`.
- [x] Garantir router placeholder para `fiscal`.
- [x] Garantir router placeholder para `backup`.
- [x] Garantir router placeholder para `sync`.
- [x] Garantir router placeholder para `reports`.
- [x] Usar `APIRouter` nos routers dos módulos.
- [x] Usar prefixo `/v1/<modulo>` em cada router.
- [x] Usar tags coerentes com o nome do módulo.
- [x] Criar endpoint `GET /health` em cada router placeholder quando aplicável.
- [x] Retornar payload simples com `module` e `status`.
- [x] Não implementar regra de negócio dos módulos.

### Task 07 — Registrar routers no app

- [x] Importar routers dos módulos em `backend/app/main.py` ou agregador equivalente.
- [x] Registrar routers no app criado por `create_app()`.
- [x] Garantir que endpoints dos módulos aparecem em `/api/docs`.
- [x] Evitar imports circulares.
- [x] Manter registro dos routers explícito e legível.
- [x] Não registrar módulo inexistente ou fora do escopo da Spec 03.
- [x] Não mover autorização sensível para o frontend.

### Task 08 — Criar testes de health

- [ ] Criar `backend/tests/test_health.py`.
- [ ] Usar `fastapi.testclient.TestClient`.
- [ ] Testar `GET /health`.
- [ ] Testar `GET /api/health`.
- [ ] Testar `GET /api/info`.
- [ ] Validar status code `200` para os endpoints mínimos.
- [ ] Validar payload `{"status": "ok"}` em `/health`.
- [ ] Validar payload `{"status": "ok"}` em `/api/health`.
- [ ] Validar presença de `app_name` em `/api/info`.
- [ ] Validar presença de `app_env` em `/api/info`.
- [ ] Adicionar teste para `/api/docs` ou `/api/openapi.json` quando a configuração estiver pronta.
- [ ] Não criar testes dependentes de banco, Keycloak ou internet.

### Task 09 — Validar backend no Docker

- [ ] Garantir que o Dockerfile do backend instala as dependências da Spec 03.
- [ ] Garantir que o comando do container carrega `app.main:app`.
- [ ] Rodar `cd docker && docker compose up --build backend`.
- [ ] Confirmar que o backend sobe no container.
- [ ] Confirmar que Uvicorn carrega `app.main:app`.
- [ ] Confirmar que `GET /api/health` responde no container.
- [ ] Registrar qualquer ajuste necessário para a Spec 02/Compose.
- [ ] Não validar frontend nesta task.

### Task 10 — Validar backend em debug

- [ ] Garantir que `debugpy` está disponível para o backend.
- [ ] Garantir que `docker-compose.debug.yml` sobrescreve o serviço `backend`.
- [ ] Garantir que o override de debug expõe porta `5678`.
- [ ] Rodar `cd docker && docker compose -f docker-compose.yml -f docker-compose.debug.yml up --build`.
- [ ] Confirmar que `debugpy` aguarda conexão.
- [ ] Confirmar que VS Code anexa na porta `5678`.
- [ ] Confirmar path mapping entre `backend/` local e `/app/backend`.
- [ ] Validar breakpoint em arquivo do backend quando o container estiver rodando.

---

## Critérios de aceite

- [ ] Backend FastAPI inicia no container.
- [ ] `app = create_app()` existe em `backend/app/main.py`.
- [ ] `/health` responde.
- [ ] `/api/health` responde.
- [ ] `/api/info` responde.
- [ ] `/api/docs` abre Swagger.
- [ ] `/api/openapi.json` expõe o schema OpenAPI.
- [ ] Configurações são lidas por variáveis de ambiente.
- [ ] Backend não depende de arquivo `.env` local.
- [ ] `database_url` existe em `Settings`.
- [ ] `pyproject.toml` prevê dependências runtime e dev da Spec 03.
- [ ] Testes mínimos de health passam.
- [ ] Backend roda em modo normal via Docker.
- [ ] Backend roda em modo debug com `debugpy`.
- [ ] VS Code consegue anexar ao backend em execução.
- [ ] Código continua organizado em `app/core` e `app/modules`.
- [ ] Routers placeholder aparecem no Swagger.
- [ ] Nenhuma regra de negócio complexa foi implementada.
- [ ] Login real, autorização real e integração real com Keycloak permanecem fora desta spec.
- [ ] Frontend continua sem acessar Keycloak diretamente.

---

## Test plan

- [ ] Rodar `git status --short` antes de iniciar para identificar alterações pré-existentes.
- [ ] Rodar `cd backend && pytest`.
- [ ] Rodar `cd backend && ruff check .`.
- [ ] Rodar `cd backend && ruff format --check .`.
- [ ] Rodar `cd backend && mypy app`.
- [ ] Rodar `cd backend && alembic current` se Alembic estiver configurado o suficiente nesta etapa.
- [ ] Rodar `cd docker && docker compose config`.
- [ ] Rodar `cd docker && docker compose up --build backend`.
- [ ] Validar manualmente `GET /health`.
- [ ] Validar manualmente `GET /api/health`.
- [ ] Validar manualmente `GET /api/info`.
- [ ] Validar manualmente `/api/docs`.
- [ ] Rodar `cd docker && docker compose -f docker-compose.yml -f docker-compose.debug.yml up --build`.
- [ ] Validar attach do VS Code na porta `5678`.
- [ ] Rodar `git diff -- backend docs/Tasks/03-backend-fastapi-base.md docker`.
- [ ] Revisar o diff contra `docs/codex/code-review.md`.

---

## Observações

- Esta task deve implementar apenas a base do backend FastAPI.
- Os routers dos módulos são placeholders para expor estrutura e OpenAPI.
- Autenticação real via Keycloak começa em specs futuras.
- Autorização real deve continuar planejada para backend, não para o frontend.
- Banco de dados completo, migrations reais e regras de domínio ficam fora desta etapa.
- CORS amplo é aceitável apenas para desenvolvimento local inicial e deve ser endurecido futuramente.
