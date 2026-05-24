# 0001 — Autenticação via backend

## Status

Aceita.

## Decisão

O frontend Angular não fala diretamente com Keycloak. O fluxo é:

```text
Angular -> FastAPI -> Keycloak
```

## Consequências

- Tokens sensíveis ficam no backend.
- Browser recebe apenas cookie HTTP-only.
- Autorização e auditoria ficam centralizadas no FastAPI.
