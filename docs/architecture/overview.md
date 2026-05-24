# Arquitetura

```text
Browser
  |
  v
Nginx
  |-- /       -> Angular
  |-- /api/   -> FastAPI
  |-- /auth/  -> Keycloak
```

O backend concentra autenticação, sessão, autorização e auditoria. O frontend
usa cookies HTTP-only enviados automaticamente pelo navegador.
