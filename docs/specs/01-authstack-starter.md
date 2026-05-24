# SPEC 01 — AuthStack Starter

## Objetivo

Manter um boilerplate SaaS com Angular, FastAPI, PostgreSQL, Keycloak e Nginx.

## Escopo

- Autenticação backend-owned.
- Sessão stateful em cookie HTTP-only.
- Usuário local sincronizado do Keycloak.
- RBAC mínimo.
- Auditoria básica.
- `tasks` como exemplo substituível.

## Fora do escopo

- Domínio de negócio específico.
- Login direto Angular -> Keycloak.
- Tokens no frontend.
- CRUD administrativo completo de usuários e roles.
