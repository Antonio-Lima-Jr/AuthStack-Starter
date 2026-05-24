# RBAC e Auditoria

Roles iniciais:

- `ADMIN`
- `USER`

Permissões iniciais:

- `tasks:read`
- `tasks:write`
- `audit:read`
- `users:read`
- `roles:read`

O backend aplica permissões em dependencies/services. A UI pode apenas usar as
permissões como dica visual.

A auditoria registra eventos como login, logout, refresh, acessos negados e
ações no módulo exemplo `tasks`.
