# Docker — AuthStack Starter

Ambiente local com Nginx, frontend, backend, PostgreSQL e Keycloak.

```bash
docker compose -f docker/docker-compose.yml up --build
```

Realm importado:

```text
docker/keycloak/realm/authstack-realm.json
```

Defaults:

- Realm: `authstack`
- Client: `authstack-backend`
- Usuário: `admin`
- Senha: `admin123`
