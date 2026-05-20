# 0005 — Docker Compose Dentro da Pasta Docker

## Status

Aceita.

## Decisão

O Compose principal fica em `docker/docker-compose.yml` e o arquivo real de
ambiente fica em `docker/.env`.

## Consequências

- Comandos de desenvolvimento devem apontar para a pasta `docker/`.
- `docker/.env` não deve ser versionado.
- `docker/.env.example` deve ser versionado como referência.
