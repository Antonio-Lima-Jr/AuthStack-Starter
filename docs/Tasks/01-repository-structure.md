# Tasks 01 — Estrutura do Repositório

## Objetivo

Executar a Spec 01 e criar a estrutura inicial do monorepo.

---

## Task 01 — Criar arquivos raiz

Criar:

```text
README.md
.gitignore
.editorconfig
```

### Conceito de pronto

- Os arquivos existem.
- O README explica o projeto e a estrutura.
- O `.gitignore` ignora `docker/.env`.
- O `.editorconfig` define padrões básicos.

---

## Task 02 — Criar estrutura Docker

Criar:

```text
docker/
  README.md
  docker-compose.yml
  .env.example
  postgres/init/.gitkeep
  keycloak/realm/.gitkeep
  backend/Dockerfile
  frontend/Dockerfile
  nginx/Dockerfile
```

### Conceito de pronto

- `docker/docker-compose.yml` existe.
- `docker/.env.example` existe.
- `docker/.env` não será versionado.
- Dockerfiles existem, mesmo que como placeholder inicial.

---

## Task 03 — Criar estrutura backend

Criar toda a estrutura base do backend definida na spec.

### Conceito de pronto

- `backend/app/main.py` existe.
- `backend/app/core/` existe.
- `backend/app/modules/` existe.
- Todos os módulos previstos existem.
- Todos os diretórios Python possuem `__init__.py`.

---

## Task 04 — Criar estrutura frontend

Criar toda a estrutura base do frontend definida na spec.

### Conceito de pronto

- `frontend/src/app/core/` existe.
- `frontend/src/app/shared/` existe.
- `frontend/src/app/modules/` existe.
- Todos os módulos previstos existem.
- `app.routes.ts` e `app.config.ts` existem.

---

## Task 05 — Criar estrutura Nginx

Criar:

```text
nginx/
  README.md
  nginx.conf
  conf.d/default.conf
```

### Conceito de pronto

- Nginx está previsto como proxy reverso.
- `default.conf` contém rotas para `/`, `/api` e `/auth`.

---

## Task 06 — Criar documentação

Criar:

```text
docs/architecture/
docs/specs/
docs/decisions/
```

### Conceito de pronto

- Documentação inicial existe.
- Decisões técnicas principais estão registradas.
- A Spec 01 está salva em `docs/specs/01-repository-structure.md`.

---

## Task 07 — Criar scripts

Criar:

```text
scripts/dev/start.sh
scripts/dev/start-debug.sh
scripts/dev/stop.sh
scripts/dev/logs.sh
scripts/dev/reset-local.sh
scripts/db/migrate.sh
scripts/db/seed.sh
scripts/backup/backup-local.sh
scripts/backup/restore-local.sh
```

### Conceito de pronto

- Todos os scripts existem.
- Todos possuem `#!/usr/bin/env bash`.
- Todos possuem `set -e`.
- Scripts de dev apontam para a pasta `docker/`.

---

## Task 08 — Criar storage

Criar:

```text
storage/backups/.gitkeep
storage/prints/.gitkeep
storage/logs/.gitkeep
```

### Conceito de pronto

- Pastas existem.
- Arquivos gerados são ignorados pelo Git.
- `.gitkeep` mantém as pastas versionadas.

---

## Task 09 — Criar configuração VS Code

Criar:

```text
.vscode/launch.json
.vscode/settings.json
.devcontainer/backend/devcontainer.json
```

### Conceito de pronto

- VS Code possui configuração para attach no backend.
- Devcontainer do backend existe.
- Porta de debug prevista: `5678`.

---

## Task 10 — Criar GitHub Actions placeholders

Criar:

```text
.github/workflows/backend-ci.yml
.github/workflows/frontend-ci.yml
```

### Conceito de pronto

- Workflows existem.
- Podem ser placeholders.
- Estrutura está pronta para CI futuro.
