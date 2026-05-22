# Docker local

Esta pasta concentra a infraestrutura local de desenvolvimento do projeto.

## Objetivo

Preparar a base para subir o ambiente local com Docker Compose, mantendo frontend, backend, PostgreSQL, Keycloak e Nginx organizados dentro do monorepo.

## Estrutura

- `docker-compose.yml`: orquestra os serviços locais.
- `.env.example`: exemplo das variaveis de ambiente usadas pelo Compose.
- `backend/Dockerfile`: imagem do backend FastAPI.
- `frontend/Dockerfile`: imagem do frontend Angular.
- `nginx/Dockerfile`: imagem do proxy reverso local.
- `postgres/init/`: scripts e placeholders de inicializacao do banco.
- `keycloak/realm/`: espaco para arquivos de realm do Keycloak.

## Convencoes

- O arquivo real de ambiente deve ser `docker/.env`.
- O arquivo `docker/.env` nao deve ser versionado.
- O arquivo `docker/.env.example` deve ser versionado.
- Cada servico do Compose deve declarar explicitamente suas variaveis em `environment`.
- O Compose desta V1 deve permanecer dentro da pasta `docker/`.
- O backend usa `gunicorn` com `uvicorn-worker` no comando padrão do container.
- O modo debug usa `uvicorn --reload` com `debugpy` para permitir attach do VS Code.

## Comandos principais

Crie o `.env` local:

```bash
cp .env.example .env
```

Suba o ambiente padrão:

```bash
cd docker
docker compose -f docker-compose.yml up --build
```

Suba o ambiente em background:

```bash
cd docker
docker compose -f docker-compose.yml up -d --build
```

Build de produção do backend:

```bash
docker build -f docker/backend/Dockerfile --target production -t pdv-backend:production .
```

Debug do backend com override:

```bash
cd docker
docker compose -f docker-compose.yml -f docker-compose.debug.yml up --build
```

Logs e parada:

```bash
cd docker
docker compose -f docker-compose.yml logs -f
docker compose -f docker-compose.yml down
```

## Login local

O login da aplicação usa o fluxo `Angular -> FastAPI -> Keycloak`.

- Aplicação: `http://localhost/`
- Auth API via Nginx: `http://localhost/api/v1/auth/*`
- Realm local: `pdv-distribuidora`
- Client local: `pdv-backend`
- Usuário dev: `admin`
- Senha dev: `admin123`

O realm é importado de `docker/keycloak/realm/pdv-distribuidora-realm.json`. Se o volume local do Keycloak já existir, recrie o ambiente para que o import do realm seja aplicado.

## Escopo desta etapa

Nesta etapa, os arquivos servem como placeholders estruturais. A implementacao funcional do ambiente local fica para a proxima spec.
