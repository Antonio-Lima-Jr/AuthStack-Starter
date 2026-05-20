# Nginx

Configuração inicial do Nginx como proxy reverso local do PDV.

Esta etapa cria apenas placeholders para a estrutura do repositório. A
integração final com Docker Compose, healthchecks e ajustes de rede serão
tratados nas próximas specs.

## Rotas previstas

- `/`: frontend Angular.
- `/api/`: backend FastAPI.
- `/auth/`: Keycloak local.

## Regras do projeto

- O acesso do usuário deve passar pelo Nginx.
- O frontend deve chamar o backend FastAPI para autenticação e APIs.
- O frontend não deve chamar Keycloak diretamente; o fluxo esperado é
  `Angular -> FastAPI -> Keycloak`.
