# Documentação — AuthStack Starter

AuthStack Starter é um boilerplate SaaS para iniciar aplicações com autenticação
backend-owned, RBAC mínimo e auditoria.

## Decisões principais

- Angular chama somente o FastAPI.
- FastAPI autentica no Keycloak.
- O navegador recebe apenas `authstack_session_id` em cookie HTTP-only.
- Tokens do Keycloak ficam no backend e são criptografados antes da persistência.
- Autorização real acontece no backend.
- Auditoria registra ações sensíveis.

## Estrutura de referência

```text
backend/app/modules/
  auth/
  users/
  roles/
  audit/
  tasks/

frontend/src/app/modules/
  login/
  dashboard/
  tasks/
```

O módulo `tasks` é apenas um exemplo de feature protegida.
