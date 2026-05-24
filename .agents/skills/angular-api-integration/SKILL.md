---
name: angular-api-integration
description: Implementa integração Angular com a API FastAPI do AuthStack sem expor Keycloak ou tokens no frontend.
---

# Skill: Angular API Integration

Use quando integrar telas Angular com o backend.

Regras:

- Chame somente `/api/v1/*`.
- Nunca chame Keycloak diretamente.
- Use `withCredentials` para chamadas autenticadas.
- Não use `localStorage`, `sessionStorage` ou `document.cookie` para tokens.
- Trate 401 e 403 explicitamente.
