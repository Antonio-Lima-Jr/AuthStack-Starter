# 0003 — Autenticação Via Backend Com Keycloak

## Status

Aceita.

## Decisão

O frontend Angular não acessa Keycloak diretamente. O fluxo obrigatório é:

```text
Angular -> FastAPI -> Keycloak
```

## Consequências

- O backend concentra autenticação, sessão, autorização e auditoria.
- O frontend chama APIs do backend e trata respostas como 401 e 403.
- Tokens sensíveis não devem ser armazenados no bundle ou em `localStorage`.
