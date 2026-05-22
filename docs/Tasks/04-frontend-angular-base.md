# Tasks 04 — Frontend Angular Base

## Objetivo

Executar a Spec 04 e criar o frontend Angular base funcional.

---

## Task 01 — Criar projeto Angular

Criar projeto Angular dentro de `frontend/`.

### Conceito de pronto

- `package.json` existe.
- `angular.json` existe.
- `src/main.ts` existe.
- Projeto compila.

---

## Task 02 — Criar estrutura `core`, `shared` e `modules`

Criar estrutura definida na spec.

### Conceito de pronto

- `core/` existe.
- `shared/` existe.
- `modules/` existe.
- Módulos de negócio previstos existem.

---

## Task 03 — Criar rotas iniciais

Criar ou atualizar:

```text
frontend/src/app/app.routes.ts
```

Com rotas:

- `/login`;
- `/`.

### Conceito de pronto

- `/login` abre tela de login placeholder.
- `/` abre dashboard placeholder.
- rota inválida redireciona para `/`.

---

## Task 04 — Configurar `app.config.ts`

Adicionar router e HttpClient.

### Conceito de pronto

- App usa `provideRouter`.
- App usa `provideHttpClient`.
- Interceptor inicial está registrado, se aplicável.

---

## Task 05 — Criar `ApiService`

Criar serviço em:

```text
frontend/src/app/core/services/api.service.ts
```

### Conceito de pronto

- Serviço usa `/api` como base.
- Serviço possui método `getHealth`.
- Serviço possui método `getInfo`.
- Serviço não chama Keycloak diretamente.

---

## Task 06 — Criar interceptor inicial

Criar:

```text
frontend/src/app/core/interceptors/api.interceptor.ts
```

### Conceito de pronto

- Interceptor existe.
- Requisições usam `withCredentials: true`.
- Estrutura está pronta para tratar 401 e 403 no futuro.

---

## Task 07 — Criar AuthService placeholder

Criar:

```text
frontend/src/app/core/auth/auth.service.ts
```

### Conceito de pronto

- `AuthService` existe.
- Métodos `login`, `logout` e `isAuthenticated` existem.
- Login real não é implementado ainda.

---

## Task 08 — Criar tela de login placeholder

Criar componente de login.

### Conceito de pronto

- Tela `/login` existe.
- A tela informa que o login será via backend.
- A tela não chama Keycloak diretamente.

---

## Task 09 — Criar dashboard placeholder

Criar componente de dashboard.

### Conceito de pronto

- Dashboard existe.
- Mostra nome do sistema.
- Lista módulos futuros do PDV.
- Pode chamar `/api/v1/info` ou `/api/v1/health`, se simples.

---

## Task 10 — Validar frontend no Docker

Rodar:

```bash
cd docker
docker compose up --build frontend
```

### Conceito de pronto

- Container do frontend sobe.
- Angular escuta em `0.0.0.0`.
- Frontend abre pela porta definida.

---

## Task 11 — Validar frontend via Nginx

Rodar ambiente completo:

```bash
cd docker
docker compose up --build
```

### Conceito de pronto

- `http://localhost` abre frontend via Nginx.
- `/api/v1/health` continua funcionando via Nginx.
- Frontend não tenta acessar Keycloak diretamente.
