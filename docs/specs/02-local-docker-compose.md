# Spec 02 — Docker Compose Local com PostgreSQL, Keycloak e Nginx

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

Implementar o ambiente local de desenvolvimento usando Docker Compose dentro da pasta `docker/`.

O ambiente deve subir os seguintes serviços:

- `nginx`
- `backend`
- `frontend`
- `postgres`
- `keycloak`

Também deve existir um serviço opcional:

- `backend-debug`

O objetivo desta etapa é permitir iniciar a infraestrutura local com:

```bash
cd docker
docker compose up --build
```

E iniciar o backend em modo debug com:

```bash
cd docker
docker compose --profile debug up --build backend-debug
```

---

## 2. Escopo

Esta etapa deve deixar o ambiente de containers funcional o suficiente para:

- subir PostgreSQL;
- subir Keycloak;
- subir backend FastAPI básico;
- subir frontend Angular básico;
- subir Nginx como proxy reverso;
- expor o sistema via porta do Nginx;
- permitir debug do backend com `debugpy`.

Esta etapa ainda não precisa implementar login real, migrations completas, regras de negócio ou telas finais.

---

## 3. Arquivos principais

```text
docker/
  docker-compose.yml
  .env.example
  backend/Dockerfile
  frontend/Dockerfile
  nginx/Dockerfile
  postgres/init/01-create-keycloak-db.sql
  keycloak/realm/.gitkeep
```

---

## 4. `docker/.env.example`

```env
APP_ENV=local
APP_NAME=PDV Distribuidora

COMPOSE_PROJECT_NAME=pdv_distribuidora

NGINX_PORT=80

BACKEND_HOST=backend
BACKEND_PORT=8000
BACKEND_DEBUG_PORT=5678
BACKEND_RELOAD=true

FRONTEND_HOST=frontend
FRONTEND_PORT=4200

POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=pdv
POSTGRES_USER=pdv_user
POSTGRES_PASSWORD=pdv_password

KEYCLOAK_DB=keycloak
KEYCLOAK_HOST=keycloak
KEYCLOAK_PORT=8080
KEYCLOAK_ADMIN=admin
KEYCLOAK_ADMIN_PASSWORD=admin

KEYCLOAK_REALM=pdv-distribuidora
KEYCLOAK_CLIENT_ID=pdv-backend
KEYCLOAK_CLIENT_SECRET=change-me

BACKUP_DIR=/app/storage/backups
LOG_DIR=/app/storage/logs
PRINT_DIR=/app/storage/prints
```

---

## 5. PostgreSQL

O PostgreSQL será usado para:

- banco da aplicação;
- banco do Keycloak.

Criar:

```text
docker/postgres/init/01-create-keycloak-db.sql
```

Conteúdo:

```sql
CREATE DATABASE keycloak;
```

---

## 6. Dockerfile do backend

Arquivo:

```text
docker/backend/Dockerfile
```

Requisitos:

- usar Python 3.12;
- instalar dependências do `backend/pyproject.toml`;
- usar `/app/backend` como diretório de trabalho;
- rodar FastAPI com Uvicorn;
- permitir `debugpy`.

Exemplo:

```dockerfile
FROM python:3.12-slim

WORKDIR /app/backend

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN pip install --upgrade pip

COPY backend/pyproject.toml /app/backend/pyproject.toml

RUN pip install -e ".[dev]"

COPY backend /app/backend

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

---

## 7. Dockerfile do frontend

Arquivo:

```text
docker/frontend/Dockerfile
```

Exemplo:

```dockerfile
FROM node:22-alpine

WORKDIR /app/frontend

COPY frontend/package*.json ./

RUN npm install

COPY frontend /app/frontend

CMD ["npm", "start", "--", "--host", "0.0.0.0"]
```

---

## 8. Dockerfile do Nginx

Arquivo:

```text
docker/nginx/Dockerfile
```

Exemplo:

```dockerfile
FROM nginx:1.27-alpine

COPY nginx/nginx.conf /etc/nginx/nginx.conf
COPY nginx/conf.d/default.conf /etc/nginx/conf.d/default.conf
```

---

## 9. `docker/docker-compose.yml`

O Compose deve:

- estar dentro da pasta `docker/`;
- usar `context: ..`;
- declarar explicitamente `environment` em todos os serviços;
- usar network `pdv_network`;
- usar volume nomeado para PostgreSQL;
- ter profile `debug` para o serviço `backend-debug`.

Modelo esperado:

```yaml
services:
  nginx:
    build:
      context: ..
      dockerfile: docker/nginx/Dockerfile
    container_name: pdv_nginx
    ports:
      - "${NGINX_PORT}:80"
    environment:
      NGINX_PORT: ${NGINX_PORT}
      BACKEND_HOST: ${BACKEND_HOST}
      BACKEND_PORT: ${BACKEND_PORT}
      FRONTEND_HOST: ${FRONTEND_HOST}
      FRONTEND_PORT: ${FRONTEND_PORT}
      KEYCLOAK_HOST: ${KEYCLOAK_HOST}
      KEYCLOAK_PORT: ${KEYCLOAK_PORT}
    depends_on:
      - backend
      - frontend
      - keycloak
    networks:
      - pdv_network

  backend:
    build:
      context: ..
      dockerfile: docker/backend/Dockerfile
    container_name: pdv_backend
    ports:
      - "${BACKEND_PORT}:8000"
    volumes:
      - ../backend:/app/backend
      - ../storage:/app/storage
    environment:
      APP_ENV: ${APP_ENV}
      APP_NAME: ${APP_NAME}
      POSTGRES_HOST: ${POSTGRES_HOST}
      POSTGRES_PORT: ${POSTGRES_PORT}
      POSTGRES_DB: ${POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      KEYCLOAK_HOST: ${KEYCLOAK_HOST}
      KEYCLOAK_PORT: ${KEYCLOAK_PORT}
      KEYCLOAK_REALM: ${KEYCLOAK_REALM}
      KEYCLOAK_CLIENT_ID: ${KEYCLOAK_CLIENT_ID}
      KEYCLOAK_CLIENT_SECRET: ${KEYCLOAK_CLIENT_SECRET}
      BACKUP_DIR: ${BACKUP_DIR}
      LOG_DIR: ${LOG_DIR}
      PRINT_DIR: ${PRINT_DIR}
    depends_on:
      - postgres
      - keycloak
    networks:
      - pdv_network

  backend-debug:
    profiles:
      - debug
    build:
      context: ..
      dockerfile: docker/backend/Dockerfile
    container_name: pdv_backend_debug
    ports:
      - "${BACKEND_PORT}:8000"
      - "${BACKEND_DEBUG_PORT}:5678"
    volumes:
      - ../backend:/app/backend
      - ../storage:/app/storage
    environment:
      APP_ENV: ${APP_ENV}
      APP_NAME: ${APP_NAME}
      BACKEND_DEBUG_PORT: ${BACKEND_DEBUG_PORT}
      POSTGRES_HOST: ${POSTGRES_HOST}
      POSTGRES_PORT: ${POSTGRES_PORT}
      POSTGRES_DB: ${POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      KEYCLOAK_HOST: ${KEYCLOAK_HOST}
      KEYCLOAK_PORT: ${KEYCLOAK_PORT}
      KEYCLOAK_REALM: ${KEYCLOAK_REALM}
      KEYCLOAK_CLIENT_ID: ${KEYCLOAK_CLIENT_ID}
      KEYCLOAK_CLIENT_SECRET: ${KEYCLOAK_CLIENT_SECRET}
      BACKUP_DIR: ${BACKUP_DIR}
      LOG_DIR: ${LOG_DIR}
      PRINT_DIR: ${PRINT_DIR}
    command: >
      python -m debugpy
      --listen 0.0.0.0:5678
      --wait-for-client
      -m uvicorn app.main:app
      --host 0.0.0.0
      --port 8000
      --reload
    depends_on:
      - postgres
      - keycloak
    networks:
      - pdv_network

  frontend:
    build:
      context: ..
      dockerfile: docker/frontend/Dockerfile
    container_name: pdv_frontend
    ports:
      - "${FRONTEND_PORT}:4200"
    volumes:
      - ../frontend:/app/frontend
    environment:
      APP_ENV: ${APP_ENV}
      FRONTEND_HOST: ${FRONTEND_HOST}
      FRONTEND_PORT: ${FRONTEND_PORT}
      BACKEND_HOST: ${BACKEND_HOST}
      BACKEND_PORT: ${BACKEND_PORT}
    networks:
      - pdv_network

  postgres:
    image: postgres:16
    container_name: pdv_postgres
    ports:
      - "${POSTGRES_PORT}:5432"
    environment:
      POSTGRES_DB: ${POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - pdv_postgres_data:/var/lib/postgresql/data
      - ./postgres/init:/docker-entrypoint-initdb.d
    networks:
      - pdv_network

  keycloak:
    image: quay.io/keycloak/keycloak:26.0
    container_name: pdv_keycloak
    ports:
      - "${KEYCLOAK_PORT}:8080"
    environment:
      KEYCLOAK_ADMIN: ${KEYCLOAK_ADMIN}
      KEYCLOAK_ADMIN_PASSWORD: ${KEYCLOAK_ADMIN_PASSWORD}
      KC_DB: postgres
      KC_DB_URL_HOST: ${POSTGRES_HOST}
      KC_DB_URL_PORT: ${POSTGRES_PORT}
      KC_DB_URL_DATABASE: ${KEYCLOAK_DB}
      KC_DB_USERNAME: ${POSTGRES_USER}
      KC_DB_PASSWORD: ${POSTGRES_PASSWORD}
      KC_HTTP_RELATIVE_PATH: /auth
    command:
      - start-dev
    depends_on:
      - postgres
    networks:
      - pdv_network

volumes:
  pdv_postgres_data:

networks:
  pdv_network:
    driver: bridge
```

---

## 10. Nginx

O Nginx deve rotear:

```text
/      -> frontend:4200
/api   -> backend:8000
/auth  -> keycloak:8080
```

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
        proxy_pass http://backend:8000/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /auth/ {
        proxy_pass http://keycloak:8080/auth/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

---

## 11. Scripts

Criar ou atualizar:

```text
scripts/dev/start.sh
scripts/dev/start-debug.sh
scripts/dev/stop.sh
scripts/dev/logs.sh
scripts/dev/reset-local.sh
```

Cada script deve usar:

```bash
cd "$(dirname "$0")/../../docker"
```

E executar o Compose com:

```bash
docker compose --env-file .env ...
```

---

## 12. Conceito de pronto

Esta spec estará pronta quando:

- `cd docker && docker compose up --build` subir os serviços;
- PostgreSQL iniciar corretamente;
- Keycloak iniciar corretamente;
- backend iniciar;
- frontend iniciar;
- Nginx iniciar;
- `http://localhost` apontar para o frontend via Nginx;
- `http://localhost/api/health` apontar para o backend;
- `http://localhost/auth` apontar para o Keycloak;
- `backend-debug` puder ser iniciado com profile `debug`;
- porta `5678` estiver disponível para attach do VS Code;
- todos os serviços declararem explicitamente suas variáveis em `environment`;
- `docker/.env.example` estiver atualizado;
- `docker/.env` não estiver versionado.
