# 0004 — Nginx Como Proxy Reverso

## Status

Aceita.

## Decisão

O Nginx será usado como proxy reverso local para concentrar o acesso aos
serviços do PDV.

## Consequências

- Operadores acessam uma entrada HTTP local.
- Rotas como `/`, `/api/` e `/auth/` podem ser encaminhadas para serviços
  internos.
- A configuração final depende da spec de Docker Compose local.
