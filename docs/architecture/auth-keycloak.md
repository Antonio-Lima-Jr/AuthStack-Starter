# Autenticação Com Keycloak

O projeto usa Keycloak local, mas a integração deve ser feita pelo backend.

## Regra Principal

```text
Angular -> FastAPI -> Keycloak
```

O Angular não deve chamar Keycloak diretamente nem armazenar tokens sensíveis em
`localStorage`.

## Responsabilidades

- Angular: envia credenciais e solicita sessão ao backend.
- FastAPI: conversa com Keycloak, valida sessão e aplica autorização.
- Keycloak: gerencia identidades, credenciais e dados de autenticação.
