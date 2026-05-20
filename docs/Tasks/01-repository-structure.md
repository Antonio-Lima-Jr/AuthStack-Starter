# Tasks 01 — Estrutura do Repositório

## Objetivo

Executar a [Spec 01 — Estrutura do Repositório](../specs/01-repository-structure.md) e criar a estrutura inicial do monorepo.

Esta etapa cria estrutura, arquivos de base e placeholders. Ela não deve implementar regras de negócio e não precisa deixar a aplicação funcional. A entrega deve preparar o projeto para as próximas specs:

- Spec 02: Docker Compose local.
- Spec 03: Backend FastAPI base.
- Spec 04: Frontend Angular base.

---

## Ajustes de documentação

- [x] Revisar esta task para usar checklist Markdown com `- [ ]`.
- [x] Alinhar esta task com a estrutura definida em `docs/specs/01-repository-structure.md`.
- [x] Deixar explícito que esta spec cria estrutura e placeholders, não aplicação funcional.
- [x] Registrar que o Compose fica em `docker/docker-compose.yml`.
- [x] Registrar que o `.env` real fica em `docker/.env` e não deve ser versionado.
- [x] Registrar que `docker/.env.example` deve ser versionado.
- [x] Garantir que a documentação deixe claro que o frontend não acessa Keycloak diretamente.

---

## Checklist de implementação

### 1. Arquivos raiz

- [x] Criar `README.md`.
- [x] Criar `.gitignore`.
- [x] Criar `.editorconfig`.
- [x] Garantir que o README explique objetivo, stack, arquitetura local-first, Nginx, Docker Compose, debug e responsabilidade das principais pastas.
- [x] Configurar `.gitignore` para ignorar `docker/.env`.
- [x] Configurar `.gitignore` para ignorar caches Python, como `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`, `.venv/` e `venv/`.
- [x] Configurar `.gitignore` para ignorar `node_modules/`, `dist/` e `.angular/`.
- [x] Configurar `.gitignore` para ignorar dados locais Docker, como `docker-data/`, `postgres-data/` e `keycloak-data/`.
- [x] Configurar `.gitignore` para ignorar arquivos gerados em `storage/backups/`, `storage/logs/` e `storage/prints/`, preservando os `.gitkeep`.
- [x] Configurar `.editorconfig` com padrões básicos de charset, final de linha, indentação e newline final.

### 2. Docker

- [x] Criar `docker/README.md`.
- [x] Criar `docker/docker-compose.yml`.
- [x] Criar `docker/.env.example`.
- [x] Criar `docker/postgres/init/.gitkeep`.
- [x] Criar `docker/keycloak/realm/.gitkeep`.
- [x] Criar `docker/backend/Dockerfile`.
- [x] Criar `docker/frontend/Dockerfile`.
- [x] Criar `docker/nginx/Dockerfile`.
- [x] Garantir que `docker/.env` não seja versionado.
- [x] Garantir que `docker/.env.example` seja versionado.
- [x] Deixar claro nos placeholders que cada serviço do Compose deverá declarar explicitamente suas variáveis em `environment`.

### 3. Backend

- [x] Criar `backend/README.md`.
- [x] Criar `backend/pyproject.toml`.
- [x] Criar `backend/alembic.ini`.
- [x] Criar `backend/app/__init__.py`.
- [x] Criar `backend/app/main.py`.
- [x] Criar `backend/app/core/__init__.py`.
- [x] Criar `backend/app/core/config.py`.
- [x] Criar `backend/app/core/database.py`.
- [x] Criar `backend/app/core/security.py`.
- [x] Criar `backend/app/core/keycloak.py`.
- [x] Criar `backend/app/core/permissions.py`.
- [x] Criar `backend/app/core/audit.py`.
- [x] Criar `backend/app/core/exceptions.py`.
- [x] Criar `backend/app/modules/__init__.py`.
- [x] Criar os módulos backend previstos: `auth`, `users`, `roles`, `products`, `inventory`, `cash_register`, `sales`, `payments`, `printing`, `delivery`, `customers`, `containers`, `fiscal`, `settings`, `backup`, `sync` e `reports`.
- [x] Garantir `__init__.py` em todos os diretórios Python necessários.
- [x] Criar arquivos base dos módulos conforme a Spec 01: `router.py`, `service.py`, `repository.py`, `schemas.py`, `models.py` quando aplicável.
- [x] Criar providers iniciais de impressão em `backend/app/modules/printing/providers/`.
- [x] Criar providers iniciais fiscais em `backend/app/modules/fiscal/providers/`.
- [x] Criar `backend/app/modules/fiscal/provider.py`.
- [x] Criar `backend/app/migrations/README.md`.
- [x] Criar `backend/tests/__init__.py`.
- [x] Criar `backend/tests/conftest.py`.
- [x] Criar `backend/tests/unit/__init__.py`.
- [x] Criar `backend/tests/integration/__init__.py`.

### 4. Frontend

- [x] Criar `frontend/README.md`.
- [x] Criar `frontend/src/app/core/`.
- [x] Criar `frontend/src/app/core/auth/`.
- [x] Criar `frontend/src/app/core/guards/`.
- [x] Criar `frontend/src/app/core/interceptors/`.
- [x] Criar `frontend/src/app/core/services/`.
- [x] Criar `frontend/src/app/core/layout/`.
- [x] Criar `frontend/src/app/shared/components/`.
- [x] Criar `frontend/src/app/shared/pipes/`.
- [x] Criar `frontend/src/app/shared/directives/`.
- [x] Criar `frontend/src/app/shared/models/`.
- [x] Criar `frontend/src/app/modules/`.
- [x] Criar módulos frontend previstos: `login`, `dashboard`, `pdv`, `products`, `inventory`, `cash-register`, `sales`, `payments`, `delivery`, `customers`, `containers`, `users`, `roles`, `settings` e `reports`.
- [x] Criar `frontend/src/app/app.routes.ts`.
- [x] Criar `frontend/src/app/app.config.ts`.
- [x] Deixar claro nos placeholders que o frontend chama o backend e não acessa Keycloak diretamente.

### 5. Nginx

- [x] Criar `nginx/README.md`.
- [x] Criar `nginx/nginx.conf`.
- [x] Criar `nginx/conf.d/default.conf`.
- [x] Configurar placeholder do Nginx com rota `/` para o frontend.
- [x] Configurar placeholder do Nginx com rota `/api/` para o backend.
- [x] Configurar placeholder do Nginx com rota `/auth/` para o Keycloak.

### 6. Documentação

- [x] Criar `docs/architecture/overview.md`.
- [x] Criar `docs/architecture/local-first.md`.
- [x] Criar `docs/architecture/nginx-reverse-proxy.md`.
- [x] Criar `docs/architecture/auth-keycloak.md`.
- [x] Criar `docs/architecture/permissions.md`.
- [x] Criar `docs/architecture/sync-future.md`.
- [x] Criar `docs/architecture/docker-local-dev.md`.
- [x] Criar `docs/architecture/vscode-debug.md`.
- [x] Garantir que `docs/specs/01-repository-structure.md` esteja versionado.
- [x] Criar `docs/decisions/0001-monorepo.md`.
- [x] Criar `docs/decisions/0002-local-first.md`.
- [x] Criar `docs/decisions/0003-backend-auth-via-keycloak.md`.
- [x] Criar `docs/decisions/0004-nginx-reverse-proxy.md`.
- [x] Criar `docs/decisions/0005-docker-compose-inside-docker-folder.md`.
- [x] Criar `docs/decisions/0006-container-debug-with-vscode.md`.

### 7. Scripts

- [x] Criar `scripts/README.md`.
- [x] Criar `scripts/dev/start.sh`.
- [x] Criar `scripts/dev/start-debug.sh`.
- [x] Criar `scripts/dev/stop.sh`.
- [x] Criar `scripts/dev/logs.sh`.
- [x] Criar `scripts/dev/reset-local.sh`.
- [x] Criar `scripts/db/migrate.sh`.
- [x] Criar `scripts/db/seed.sh`.
- [x] Criar `scripts/backup/backup-local.sh`.
- [x] Criar `scripts/backup/restore-local.sh`.
- [x] Garantir que todos os scripts tenham `#!/usr/bin/env bash`.
- [x] Garantir que todos os scripts tenham `set -e`.
- [x] Garantir que os scripts de desenvolvimento apontem para a pasta `docker/`.

### 8. Storage local

- [x] Criar `storage/README.md`.
- [x] Criar `storage/backups/.gitkeep`.
- [x] Criar `storage/prints/.gitkeep`.
- [x] Criar `storage/logs/.gitkeep`.
- [x] Garantir que arquivos gerados nessas pastas sejam ignorados pelo Git.
- [x] Garantir que os `.gitkeep` preservem as pastas versionadas.

### 9. VS Code e devcontainer

- [ ] Criar `.vscode/launch.json`.
- [ ] Criar `.vscode/settings.json`.
- [ ] Criar `.devcontainer/backend/devcontainer.json`.
- [ ] Configurar attach do VS Code no backend.
- [ ] Prever porta de debug `5678`.
- [ ] Configurar path mapping entre `backend/` local e `/app/backend` no container.

### 10. CI

- [ ] Criar `.github/workflows/backend-ci.yml`.
- [ ] Criar `.github/workflows/frontend-ci.yml`.
- [ ] Manter workflows como placeholders, sem exigir build funcional nesta etapa.
- [ ] Deixar a estrutura pronta para validações reais nas próximas specs.

---

## Critérios de aceite

- [ ] A estrutura final bate com a árvore definida na Spec 01.
- [ ] `docker/docker-compose.yml` existe.
- [ ] `docker/.env.example` existe.
- [ ] `docker/.env` está ignorado pelo Git.
- [ ] Backend, frontend, nginx, docker, scripts, storage, docs e CI possuem estrutura inicial.
- [ ] Todos os diretórios Python necessários possuem `__init__.py`.
- [ ] Nginx está previsto como proxy reverso.
- [ ] VS Code está preparado para debug no backend.
- [ ] Nenhuma regra de negócio real foi implementada nesta etapa.
- [ ] A próxima spec, `02-local-docker-compose`, pode começar sem reorganizar pastas.
- [ ] A estrutura deixa claro que o frontend não acessa Keycloak diretamente.

---

## Test plan

- [ ] Rodar `git status --short` para confirmar os arquivos criados e evitar alterações inesperadas.
- [ ] Rodar `find . -maxdepth 4 -type f | sort` para conferir a estrutura criada.
- [ ] Verificar manualmente que todos os diretórios Python esperados possuem `__init__.py`.
- [ ] Verificar que `docker/.env` não aparece como arquivo versionável.
- [ ] Verificar que `docker/.env.example` aparece como arquivo versionável.
- [ ] Verificar que arquivos gerados em `storage/backups/`, `storage/logs/` e `storage/prints/` são ignorados.
- [ ] Verificar que `storage/backups/.gitkeep`, `storage/logs/.gitkeep` e `storage/prints/.gitkeep` continuam versionáveis.

---

## Observações

- Esta task substitui a versão anterior baseada apenas em "Conceito de pronto" por uma checklist marcável.
- A execução real da criação dos arquivos deve ser feita quando esta task for implementada.
- A Spec 01 deve permanecer limitada à estrutura inicial, deixando Compose funcional para a Spec 02, backend funcional para a Spec 03 e Angular funcional para a Spec 04.
