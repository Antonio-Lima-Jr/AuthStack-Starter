# Spec 01 — Estrutura do Repositório

# Contexto geral do projeto

Projeto: **PDV Distribuidora de Bebidas**

Este projeto será um sistema PDV local-first para uma distribuidora de bebidas.

Stack definida:

- **Proxy reverso:** Nginx
- **Frontend:** Angular
- **Backend local:** Python + FastAPI
- **Banco local:** PostgreSQL
- **Autenticação/autorização:** Keycloak local
- **Execução local:** Docker Compose
- **Modo de acesso:** navegador na rede local
- **Fluxo de autenticação:** Angular -> FastAPI -> Keycloak

Premissas importantes:

- O sistema deve funcionar sem internet, desde que o servidor local e a rede local estejam funcionando.
- O frontend nunca deve se comunicar diretamente com o Keycloak.
- O backend é a fonte da verdade para regras de negócio e autorização.
- Toda ação sensível deve ser validada no backend.
- Nginx será usado como proxy reverso local.
- O acesso final desejado será algo como `http://servidor-local`.
- Em desenvolvimento, o Docker Compose ficará dentro da pasta `docker/`.
- O arquivo `.env` real ficará dentro da pasta `docker/`.
- O arquivo `docker/.env` não deve ser versionado.
- O arquivo `docker/.env.example` deve ser versionado.
- Cada serviço no Compose deve declarar explicitamente suas variáveis em `environment`.
- O projeto deve permitir execução normal com `docker compose up --build`.
- O projeto deve permitir debug do backend no container usando VS Code e `debugpy`.

## 1. Objetivo

Criar a estrutura inicial do monorepo do projeto, preparando as bases para backend, frontend, Nginx, Docker, documentação, scripts, storage local, CI e debug com VS Code.

Esta etapa **não deve implementar regras de negócio** e **não precisa deixar a aplicação funcional**.

O objetivo é criar uma base organizada para que as próximas specs possam ser implementadas sem reestruturação.

---

## 2. Decisões obrigatórias

1. O projeto deve usar estrutura de monorepo.
2. O `docker-compose.yml` deve ficar em `docker/docker-compose.yml`.
3. O `.env` real deve ficar em `docker/.env`.
4. O `docker/.env` deve ser ignorado pelo Git.
5. O `docker/.env.example` deve ser versionado.
6. O Nginx será previsto como proxy reverso.
7. O VS Code deve ter configuração inicial para debug e attach no container.
8. O backend deve ser organizado por módulos de domínio.
9. O frontend deve ser organizado em `core`, `shared` e `modules`.
10. A estrutura deve deixar claro que o frontend não acessa o Keycloak diretamente.

---

## 3. Estrutura final esperada

```text
pdv-distribuidora/
  README.md
  .gitignore
  .editorconfig

  .vscode/
    launch.json
    settings.json

  .devcontainer/
    backend/
      devcontainer.json

  docs/
    architecture/
      overview.md
      local-first.md
      nginx-reverse-proxy.md
      auth-keycloak.md
      permissions.md
      sync-future.md
      docker-local-dev.md
      vscode-debug.md

    specs/
      01-repository-structure.md
      02-local-docker-compose.md
      03-backend-fastapi-base.md
      04-frontend-angular-base.md

    decisions/
      0001-monorepo.md
      0002-local-first.md
      0003-backend-auth-via-keycloak.md
      0004-nginx-reverse-proxy.md
      0005-docker-compose-inside-docker-folder.md
      0006-container-debug-with-vscode.md

  backend/
    README.md
    pyproject.toml
    alembic.ini
    app/
      __init__.py
      main.py
      core/
        __init__.py
        config.py
        database.py
        security.py
        keycloak.py
        permissions.py
        audit.py
        exceptions.py
      modules/
        __init__.py
        auth/
          __init__.py
          router.py
          service.py
          schemas.py
        users/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        roles/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        products/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        inventory/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        cash_register/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        sales/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        payments/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        printing/
          __init__.py
          router.py
          service.py
          providers/
            __init__.py
            mock.py
            thermal.py
        delivery/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        customers/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        containers/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        fiscal/
          __init__.py
          router.py
          service.py
          provider.py
          providers/
            __init__.py
            mock.py
            gateway.py
            acbr.py
        backup/
          __init__.py
          router.py
          service.py
        sync/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
          models.py
        reports/
          __init__.py
          router.py
          service.py
          repository.py
          schemas.py
      migrations/
        README.md
    tests/
      __init__.py
      conftest.py
      unit/
        __init__.py
      integration/
        __init__.py

  frontend/
    README.md
    src/
      app/
        core/
          auth/
          guards/
          interceptors/
          services/
          layout/
        shared/
          components/
          pipes/
          directives/
          models/
        modules/
          login/
          dashboard/
          pdv/
          products/
          inventory/
          cash-register/
          sales/
          payments/
          delivery/
          customers/
          containers/
          users/
          roles/
          settings/
          reports/
        app.routes.ts
        app.config.ts

  nginx/
    README.md
    nginx.conf
    conf.d/
      default.conf

  docker/
    README.md
    docker-compose.yml
    .env.example
    postgres/
      init/
        .gitkeep
    keycloak/
      realm/
        .gitkeep
    backend/
      Dockerfile
    frontend/
      Dockerfile
    nginx/
      Dockerfile

  scripts/
    README.md
    dev/
      start.sh
      start-debug.sh
      stop.sh
      logs.sh
      reset-local.sh
    db/
      migrate.sh
      seed.sh
    backup/
      backup-local.sh
      restore-local.sh

  storage/
    README.md
    backups/
      .gitkeep
    prints/
      .gitkeep
    logs/
      .gitkeep

  .github/
    workflows/
      backend-ci.yml
      frontend-ci.yml
```

---

## 4. Arquivos obrigatórios

### 4.1 README da raiz

Deve explicar:

- objetivo do projeto;
- stack;
- arquitetura local-first;
- uso de Nginx;
- uso de Docker Compose dentro da pasta `docker/`;
- fluxo normal de execução;
- fluxo de debug;
- ordem recomendada de desenvolvimento;
- responsabilidade das principais pastas.

### 4.2 `.gitignore`

```gitignore
# Environment files
.env
*.env
docker/.env
!docker/.env.example

# Python
__pycache__/
*.pyc
.pytest_cache/
.mypy_cache/
.ruff_cache/
.venv/
venv/

# Node / Angular
node_modules/
dist/
.angular/

# Docker local data
docker-data/
postgres-data/
keycloak-data/

# Storage local
storage/backups/*
storage/logs/*
storage/prints/*
!storage/backups/.gitkeep
!storage/logs/.gitkeep
!storage/prints/.gitkeep

# IDE
.idea/

# VS Code
.vscode/*
!.vscode/launch.json
!.vscode/settings.json

# OS
.DS_Store
Thumbs.db
```

### 4.3 `.editorconfig`

```editorconfig
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true
indent_style = space
indent_size = 2

[*.py]
indent_size = 4

[*.md]
trim_trailing_whitespace = false
```

---

## 5. Configuração inicial do VS Code

### `.vscode/launch.json`

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Attach FastAPI inside Docker",
      "type": "python",
      "request": "attach",
      "connect": {
        "host": "localhost",
        "port": 5678
      },
      "pathMappings": [
        {
          "localRoot": "${workspaceFolder}/backend",
          "remoteRoot": "/app/backend"
        }
      ]
    }
  ]
}
```

### `.devcontainer/backend/devcontainer.json`

```json
{
  "name": "PDV Backend Container",
  "dockerComposeFile": "../../docker/docker-compose.yml",
  "service": "backend",
  "workspaceFolder": "/app/backend",
  "shutdownAction": "none",
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.debugpy",
        "charliermarsh.ruff",
        "ms-azuretools.vscode-docker"
      ],
      "settings": {
        "python.defaultInterpreterPath": "/usr/local/bin/python"
      }
    }
  }
}
```

---

## 6. Nginx inicial

Arquivo:

```text
nginx/conf.d/default.conf
```

Conteúdo:

```nginx
server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://frontend:4200;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /api/ {
        proxy_pass http://backend:18080/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /auth/ {
        proxy_pass http://keycloak:8080/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## 7. Conceito de pronto

Esta spec estará pronta quando:

- a estrutura do monorepo existir;
- `docker/docker-compose.yml` existir;
- `docker/.env.example` existir;
- `docker/.env` estiver ignorado;
- backend, frontend, nginx, docker, docs, scripts e storage existirem;
- todos os diretórios Python tiverem `__init__.py`;
- Nginx estiver previsto como proxy reverso;
- VS Code estiver preparado para debug;
- scripts básicos existirem;
- README principal explicar o projeto;
- a próxima spec puder começar sem reorganização.
