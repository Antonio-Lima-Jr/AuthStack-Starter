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

- [ ] Criar `README.md`.
- [ ] Criar `.gitignore`.
- [ ] Criar `.editorconfig`.
- [ ] Garantir que o README explique objetivo, stack, arquitetura local-first, Nginx, Docker Compose, debug e responsabilidade das principais pastas.
- [ ] Configurar `.gitignore` para ignorar `docker/.env`.
- [ ] Configurar `.gitignore` para ignorar caches Python, como `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`, `.venv/` e `venv/`.
- [ ] Configurar `.gitignore` para ignorar `node_modules/`, `dist/` e `.angular/`.
- [ ] Configurar `.gitignore` para ignorar dados locais Docker, como `docker-data/`, `postgres-data/` e `keycloak-data/`.
- [ ] Configurar `.gitignore` para ignorar arquivos gerados em `storage/backups/`, `storage/logs/` e `storage/prints/`, preservando os `.gitkeep`.
- [ ] Configurar `.editorconfig` com padrões básicos de charset, final de linha, indentação e newline final.

### 2. Docker

- [ ] Criar `docker/README.md`.
- [ ] Criar `docker/docker-compose.yml`.
- [ ] Criar `docker/.env.example`.
- [ ] Criar `docker/postgres/init/.gitkeep`.
- [ ] Criar `docker/keycloak/realm/.gitkeep`.
- [ ] Criar `docker/backend/Dockerfile`.
- [ ] Criar `docker/frontend/Dockerfile`.
- [ ] Criar `docker/nginx/Dockerfile`.
- [ ] Garantir que `docker/.env` não seja versionado.
- [ ] Garantir que `docker/.env.example` seja versionado.
- [ ] Deixar claro nos placeholders que cada serviço do Compose deverá declarar explicitamente suas variáveis em `environment`.

### 3. Backend

- [ ] Criar `backend/README.md`.
- [ ] Criar `backend/pyproject.toml`.
- [ ] Criar `backend/alembic.ini`.
- [ ] Criar `backend/app/__init__.py`.
- [ ] Criar `backend/app/main.py`.
- [ ] Criar `backend/app/core/__init__.py`.
- [ ] Criar `backend/app/core/config.py`.
- [ ] Criar `backend/app/core/database.py`.
- [ ] Criar `backend/app/core/security.py`.
- [ ] Criar `backend/app/core/keycloak.py`.
- [ ] Criar `backend/app/core/permissions.py`.
- [ ] Criar `backend/app/core/audit.py`.
- [ ] Criar `backend/app/core/exceptions.py`.
- [ ] Criar `backend/app/modules/__init__.py`.
- [ ] Criar os módulos backend previstos: `auth`, `users`, `roles`, `products`, `inventory`, `cash_register`, `sales`, `payments`, `printing`, `delivery`, `customers`, `containers`, `fiscal`, `settings`, `backup`, `sync` e `reports`.
- [ ] Garantir `__init__.py` em todos os diretórios Python necessários.
- [ ] Criar arquivos base dos módulos conforme a Spec 01: `router.py`, `service.py`, `repository.py`, `schemas.py`, `models.py` quando aplicável.
- [ ] Criar providers iniciais de impressão em `backend/app/modules/printing/providers/`.
- [ ] Criar providers iniciais fiscais em `backend/app/modules/fiscal/providers/`.
- [ ] Criar `backend/app/modules/fiscal/provider.py`.
- [ ] Criar `backend/app/migrations/README.md`.
- [ ] Criar `backend/tests/__init__.py`.
- [ ] Criar `backend/tests/conftest.py`.
- [ ] Criar `backend/tests/unit/__init__.py`.
- [ ] Criar `backend/tests/integration/__init__.py`.

### 4. Frontend

- [ ] Criar `frontend/README.md`.
- [ ] Criar `frontend/src/app/core/`.
- [ ] Criar `frontend/src/app/core/auth/`.
- [ ] Criar `frontend/src/app/core/guards/`.
- [ ] Criar `frontend/src/app/core/interceptors/`.
- [ ] Criar `frontend/src/app/core/services/`.
- [ ] Criar `frontend/src/app/core/layout/`.
- [ ] Criar `frontend/src/app/shared/components/`.
- [ ] Criar `frontend/src/app/shared/pipes/`.
- [ ] Criar `frontend/src/app/shared/directives/`.
- [ ] Criar `frontend/src/app/shared/models/`.
- [ ] Criar `frontend/src/app/modules/`.
- [ ] Criar módulos frontend previstos: `login`, `dashboard`, `pdv`, `products`, `inventory`, `cash-register`, `sales`, `payments`, `delivery`, `customers`, `containers`, `users`, `roles`, `settings` e `reports`.
- [ ] Criar `frontend/src/app/app.routes.ts`.
- [ ] Criar `frontend/src/app/app.config.ts`.
- [ ] Deixar claro nos placeholders que o frontend chama o backend e não acessa Keycloak diretamente.

### 5. Nginx

- [ ] Criar `nginx/README.md`.
- [ ] Criar `nginx/nginx.conf`.
- [ ] Criar `nginx/conf.d/default.conf`.
- [ ] Configurar placeholder do Nginx com rota `/` para o frontend.
- [ ] Configurar placeholder do Nginx com rota `/api/` para o backend.
- [ ] Configurar placeholder do Nginx com rota `/auth/` para o Keycloak.

### 6. Documentação

- [ ] Criar `docs/architecture/overview.md`.
- [ ] Criar `docs/architecture/local-first.md`.
- [ ] Criar `docs/architecture/nginx-reverse-proxy.md`.
- [ ] Criar `docs/architecture/auth-keycloak.md`.
- [ ] Criar `docs/architecture/permissions.md`.
- [ ] Criar `docs/architecture/sync-future.md`.
- [ ] Criar `docs/architecture/docker-local-dev.md`.
- [ ] Criar `docs/architecture/vscode-debug.md`.
- [ ] Garantir que `docs/specs/01-repository-structure.md` esteja versionado.
- [ ] Criar `docs/decisions/0001-monorepo.md`.
- [ ] Criar `docs/decisions/0002-local-first.md`.
- [ ] Criar `docs/decisions/0003-backend-auth-via-keycloak.md`.
- [ ] Criar `docs/decisions/0004-nginx-reverse-proxy.md`.
- [ ] Criar `docs/decisions/0005-docker-compose-inside-docker-folder.md`.
- [ ] Criar `docs/decisions/0006-container-debug-with-vscode.md`.

### 7. Scripts

- [ ] Criar `scripts/README.md`.
- [ ] Criar `scripts/dev/start.sh`.
- [ ] Criar `scripts/dev/start-debug.sh`.
- [ ] Criar `scripts/dev/stop.sh`.
- [ ] Criar `scripts/dev/logs.sh`.
- [ ] Criar `scripts/dev/reset-local.sh`.
- [ ] Criar `scripts/db/migrate.sh`.
- [ ] Criar `scripts/db/seed.sh`.
- [ ] Criar `scripts/backup/backup-local.sh`.
- [ ] Criar `scripts/backup/restore-local.sh`.
- [ ] Garantir que todos os scripts tenham `#!/usr/bin/env bash`.
- [ ] Garantir que todos os scripts tenham `set -e`.
- [ ] Garantir que os scripts de desenvolvimento apontem para a pasta `docker/`.

### 8. Storage local

- [ ] Criar `storage/README.md`.
- [ ] Criar `storage/backups/.gitkeep`.
- [ ] Criar `storage/prints/.gitkeep`.
- [ ] Criar `storage/logs/.gitkeep`.
- [ ] Garantir que arquivos gerados nessas pastas sejam ignorados pelo Git.
- [ ] Garantir que os `.gitkeep` preservem as pastas versionadas.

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
