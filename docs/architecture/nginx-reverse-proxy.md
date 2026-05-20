# Nginx Como Proxy Reverso

O Nginx concentra a entrada HTTP local do PDV.

## Rotas Previstas

- `/`: frontend Angular.
- `/api/`: backend FastAPI.
- `/auth/`: Keycloak local.

## Objetivos

- Simplificar o acesso para operadores na rede local.
- Evitar que usuários precisem conhecer portas internas dos serviços.
- Preparar a futura publicação controlada de rotas sem mudar a aplicação.

As rotas reais serão ajustadas na spec de Docker Compose local.
