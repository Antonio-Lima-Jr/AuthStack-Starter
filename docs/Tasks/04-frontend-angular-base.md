# Tasks 04 — Frontend Angular Base

## Objetivo

Executar a Spec 04 e criar o frontend Angular base funcional.

---

## Task 01 — Criar projeto Angular

Criar projeto Angular dentro de `frontend/`.

### Conceito de pronto

- [x] `package.json` existe.
- [x] `angular.json` existe.
- [x] `src/main.ts` existe.
- [x] Projeto compila.

---

## Task 02 — Criar estrutura `core`, `shared` e `modules`

Criar estrutura definida na spec.

### Conceito de pronto

- [x] `core/` existe.
- [x] `shared/` existe.
- [x] `modules/` existe.
- [x] Módulos de negócio previstos existem.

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

- [x] `/login` abre tela de login placeholder.
- [x] `/` abre dashboard placeholder.
- [x] rota inválida redireciona para `/`.

---

## Task 04 — Configurar `app.config.ts`

Adicionar router e HttpClient.

### Conceito de pronto

- [x] App usa `provideRouter`.
- [x] App usa `provideHttpClient`.
- [x] Interceptor inicial está registrado, se aplicável.

---

## Task 05 — Criar `ApiService`

Criar serviço em:

```text
frontend/src/app/core/services/api.service.ts
```

### Conceito de pronto

- [x] Serviço usa `/api` como base.
- [x] Serviço possui método `getHealth`.
- [x] Serviço possui método `getInfo`.
- [x] Serviço não chama Keycloak diretamente.

---

## Task 06 — Criar interceptor inicial

Criar:

```text
frontend/src/app/core/interceptors/auth.interceptor.ts
```

### Conceito de pronto

- [x] Interceptor existe.
- [x] Requisições usam `withCredentials: true`.
- [x] Estrutura está pronta para tratar 401 e 403 no futuro.

---

## Task 07 — Criar AuthService placeholder

Criar:

```text
frontend/src/app/core/auth/auth.service.ts
```

### Conceito de pronto

- [x] `AuthService` existe.
- [x] Métodos `login`, `logout` e `isAuthenticated` existem.
- [x] Login real não é implementado ainda.

---

## Task 08 — Criar tela de login placeholder

Criar componente de login.

### Conceito de pronto

- [x] Tela `/login` existe.
- [x] A tela informa que o login será via backend.
- [x] A tela não chama Keycloak diretamente.

---

## Task 09 — Criar dashboard placeholder

Criar componente de dashboard.

### Conceito de pronto

- [x] Dashboard existe.
- [x] Mostra nome do sistema.
- [x] Lista módulos futuros do PDV.
- [x] Pode chamar `/api/v1/info` ou `/api/v1/health`, se simples.

---

## Task 10 — Validar frontend no Docker

Rodar:

```bash
cd docker
docker compose up --build frontend
```

### Conceito de pronto

- [x] Container do frontend sobe.
- [x] Angular escuta em `0.0.0.0`.
- [x] Frontend abre pela porta definida.

---

## Task 11 — Validar frontend via Nginx

Rodar ambiente completo:

```bash
cd docker
docker compose up --build
```

### Conceito de pronto

- [x] `http://localhost` abre frontend via Nginx.
- [x] `/api/v1/health` continua funcionando via Nginx.
- [x] Frontend não tenta acessar Keycloak diretamente.
