# Autenticação com Keycloak

Fluxo obrigatório:

```text
Angular -> FastAPI -> Keycloak
```

O backend usa grant de credenciais no Keycloak local para autenticar o usuário,
cria uma sessão local e envia apenas o cookie `authstack_session_id`.

Endpoints:

- `POST /api/v1/auth/login`
- `GET /api/v1/auth/me`
- `POST /api/v1/auth/refresh`
- `POST /api/v1/auth/logout`
