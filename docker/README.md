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

## Escopo desta etapa

Nesta etapa, os arquivos servem como placeholders estruturais. A implementacao funcional do ambiente local fica para a proxima spec.
