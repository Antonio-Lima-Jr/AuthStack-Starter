# Tasks 02 — Docker Compose Local com PostgreSQL, Keycloak e Nginx

## Objetivo

Executar a Spec 02 e deixar o ambiente local de containers funcional.

---

## Task 01 — Criar `docker/.env.example`

Adicionar todas as variáveis necessárias para app, Nginx, backend, frontend, PostgreSQL, Keycloak, storage e debug.

### Conceito de pronto

- `docker/.env.example` existe.
- Todas as variáveis usadas no Compose estão declaradas.
- Não há segredo real no arquivo.

---

## Task 02 — Criar script de init do PostgreSQL

Criar:

```text
docker/postgres/init/01-create-keycloak-db.sql
```

### Conceito de pronto

- Banco `keycloak` é criado no primeiro start do volume.
- Script está dentro da pasta de init do Postgres.

---

## Task 03 — Implementar Dockerfile do backend

Criar Dockerfile funcional para FastAPI.

### Conceito de pronto

- Imagem do backend builda.
- Dependências são instaladas.
- Backend roda com Uvicorn.
- `debugpy` fica disponível para modo debug.

---

## Task 04 — Implementar Dockerfile do frontend

Criar Dockerfile funcional para Angular.

### Conceito de pronto

- Imagem do frontend builda.
- Dependências Node são instaladas.
- Angular roda em `0.0.0.0`.

---

## Task 05 — Implementar Dockerfile do Nginx

Criar Dockerfile do Nginx copiando configurações locais.

### Conceito de pronto

- Imagem do Nginx builda.
- `nginx.conf` e `default.conf` são copiados corretamente.

---

## Task 06 — Implementar `docker/docker-compose.yml`

Criar serviços:

- `nginx`;
- `backend`;
- `frontend`;
- `postgres`;
- `keycloak`.

### Conceito de pronto

- Todos os serviços existem no Compose.
- Cada serviço declara explicitamente `environment`.
- Compose usa `context: ..`.
- Serviços estão na network `pdv_network`.
- PostgreSQL usa volume nomeado.

---

## Task 07 — Configurar Nginx proxy reverso

Configurar rotas:

```text
/      -> frontend:4200
/api   -> backend:18080
/auth  -> keycloak:8080
```

### Conceito de pronto

- `http://localhost` encaminha para frontend.
- `http://localhost/api/v1/health` encaminha para backend.
- `http://localhost/auth` encaminha para Keycloak.

---

## Task 08 — Implementar scripts de desenvolvimento

Atualizar scripts de start, debug, stop, logs e reset.

### Conceito de pronto

- `start.sh` executa Compose normal.
- `start-debug.sh` executa Compose com `docker-compose.debug.yml`.
- `stop.sh` derruba containers.
- `logs.sh` acompanha logs.
- `reset-local.sh` remove volumes e sobe novamente.

---

## Task 09 — Validar execução normal

Rodar:

```bash
cd docker
cp .env.example .env
docker compose up --build
```

### Conceito de pronto

- PostgreSQL sobe.
- Keycloak sobe.
- Backend sobe.
- Frontend sobe.
- Nginx sobe.
- Não há erro bloqueante de build.

---

## Task 10 — Validar execução em debug

Rodar:

```bash
cd docker
docker compose -f docker-compose.yml -f docker-compose.debug.yml up --build
```

### Conceito de pronto

- Backend sobe com `debugpy` usando `docker-compose.debug.yml`.
- Porta `5678` fica aberta.
- VS Code consegue anexar ao processo.
