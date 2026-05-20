# Sincronização Futura

A V1 deve preparar sincronização futura sem adicionar complexidade operacional
desnecessária.

## Preparação na Modelagem

- Usar UUIDs nas entidades principais.
- Prever `company_id` e `branch_id`.
- Registrar `created_at` e `updated_at`.
- Usar `deleted_at` quando exclusão lógica fizer sentido.

## Fora da V1 Inicial

- SaaS completo.
- Multiempresa operacional.
- Multifilial operacional.
- Sincronização central em produção.

Esses pontos devem orientar a arquitetura, mas não bloquear a entrega local.
