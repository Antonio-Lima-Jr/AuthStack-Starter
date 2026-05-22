# SPEC 05 — Login via Backend usando Keycloak

## 1. Contexto

Os itens abaixo já foram concluídos no projeto:

1. Estrutura do repositório
2. Docker Compose local com PostgreSQL e Keycloak
3. Backend FastAPI base
4. Frontend Angular base

A partir desta etapa, o projeto passa a seguir uma abordagem incremental orientada a valor, inspirada no manifesto ágil. O próximo incremento deve entregar uma base real de segurança para o PDV, permitindo que usuários façam login e acessem áreas protegidas da aplicação.

Esta spec cobre o item:

```text
5. Login via backend usando Keycloak
```

A decisão arquitetural final para autenticação é:

```text
Angular → FastAPI → Keycloak
```

O frontend Angular não deve falar diretamente com o Keycloak.

O backend FastAPI será responsável por:

- receber credenciais do frontend;
- autenticar o usuário no Keycloak;
- receber os tokens emitidos pelo Keycloak;
- criar e gerenciar uma sessão local no backend;
- enviar ao navegador apenas um cookie HTTP-only com o identificador opaco da sessão;
- validar a sessão local nas requisições protegidas;
- validar ou renovar os tokens do Keycloak quando necessário;
- expor dados básicos do usuário autenticado para o frontend;
- preparar a base para permissões, auditoria e autorização fina na próxima etapa.

## 2. Objetivo

Implementar o fluxo de login da aplicação usando Keycloak local como provedor de identidade, com sessão gerenciada pelo backend FastAPI.

Ao final desta spec, o usuário deve conseguir:

- acessar a tela de login no Angular;
- informar usuário e senha;
- autenticar no Keycloak por meio do FastAPI;
- receber uma sessão de aplicação via cookie HTTP-only;
- acessar rotas protegidas;
- consultar o usuário logado;
- realizar logout;
- ter a sessão renovada quando o access token do Keycloak expirar, se o refresh token ainda for válido.

## 3. Decisão arquitetural

### 3.1 Fluxo escolhido

```text
Angular → FastAPI → Keycloak
```

### 3.2 Sessão escolhida

A aplicação usará sessão stateful gerenciada pelo backend.

O Keycloak continuará sendo o emissor oficial dos tokens OIDC/JWT.

O frontend Angular não receberá:

- access_token;
- refresh_token;
- id_token;
- JWT próprio do backend.

O navegador receberá apenas:

```text
pdv_session_id=<id-opaco-da-sessao>
```

Esse identificador será salvo em cookie HTTP-only.

### 3.3 O que o backend armazena

Após login bem-sucedido no Keycloak, o FastAPI deverá criar uma sessão local e armazenar os tokens emitidos pelo Keycloak vinculados a essa sessão.

A sessão deve ser salva no banco local da aplicação.

Campos sugeridos:

```text
auth_sessions
- id
- user_id
- keycloak_subject
- access_token_encrypted
- refresh_token_encrypted
- id_token_encrypted
- access_token_expires_at
- refresh_token_expires_at
- user_agent
- ip_address
- revoked_at
- created_at
- updated_at
- last_used_at
```

Observação: os tokens do Keycloak não devem ser registrados em logs.

## 4. Valor entregue

Esta entrega cria a base mínima para segurança operacional do PDV.

Ela desbloqueia as próximas etapas:

- usuários;
- cargos;
- permissões;
- auditoria;
- produtos protegidos por autenticação;
- caixa protegido por usuário logado;
- vendas com operador identificado;
- autorização de supervisor no futuro.

## 5. Escopo

### 5.1 Backend

Criar ou ajustar:

```text
backend/
  app/
    core/
      config.py
      keycloak.py
      security.py
      sessions.py
      exceptions.py

    modules/
      auth/
        router.py
        service.py
        schemas.py
        models.py
        repository.py
```

### 5.2 Frontend

Criar ou ajustar:

```text
frontend/
  src/
    app/
      modules/
        login/

      core/
        auth/
          auth.service.ts
          auth.models.ts
        guards/
          auth.guard.ts
        interceptors/
          auth.interceptor.ts
```

## 6. Fora do escopo

Esta spec não deve implementar ainda:

- CRUD completo de usuários;
- CRUD completo de cargos;
- matriz completa de permissões;
- autorização por supervisor;
- auditoria completa;
- recuperação de senha;
- MFA;
- gestão avançada de sessões pelo usuário;
- login social;
- login direto Angular → Keycloak;
- JWT próprio emitido pelo backend.

Esses itens devem ser tratados em specs futuras, principalmente:

```text
06 — Usuários, cargos e permissões
```

## 7. Fluxo detalhado

### 7.1 Login

```text
1. Usuário acessa o Angular.
2. Angular exibe a tela de login.
3. Angular envia username/password para POST /api/v1/auth/login.
4. FastAPI chama o Keycloak.
5. Keycloak valida as credenciais.
6. Keycloak retorna access_token, refresh_token e id_token, se configurado.
7. FastAPI valida a resposta do Keycloak.
8. FastAPI extrai a identidade principal do usuário.
9. FastAPI cria ou sincroniza o usuário local mínimo, se necessário.
10. FastAPI cria uma sessão local no banco.
11. FastAPI salva os tokens do Keycloak vinculados à sessão.
12. FastAPI envia cookie HTTP-only com pdv_session_id.
13. Angular recebe apenas dados básicos do usuário.
14. Angular redireciona para a área protegida.
```

### 7.2 Requisição autenticada

```text
1. Angular chama uma rota protegida, por exemplo GET /api/products.
2. O navegador envia automaticamente o cookie pdv_session_id.
3. FastAPI lê o cookie.
4. FastAPI busca a sessão no banco.
5. FastAPI valida se a sessão existe e não foi revogada.
6. FastAPI verifica a validade do access_token do Keycloak.
7. Se válido, FastAPI extrai dados do token.
8. Se expirado, FastAPI tenta renovar usando o refresh_token.
9. FastAPI atualiza a sessão, se houver renovação.
10. FastAPI carrega o usuário local.
11. FastAPI permite a execução da rota protegida.
```

### 7.3 Refresh automático

O refresh pode acontecer de duas formas:

1. Sob demanda, quando uma rota protegida detectar access token expirado.
2. Via endpoint explícito `POST /api/v1/auth/refresh`.

Fluxo:

```text
1. FastAPI identifica que o access_token expirou.
2. FastAPI usa o refresh_token salvo na sessão local.
3. FastAPI chama o Keycloak.
4. Keycloak retorna novo access_token e, se aplicável, novo refresh_token.
5. FastAPI atualiza a sessão local.
6. FastAPI mantém o mesmo pdv_session_id, salvo se houver decisão explícita de rotacionar sessão.
```

### 7.4 Logout

```text
1. Angular chama POST /api/v1/auth/logout.
2. O navegador envia o cookie pdv_session_id.
3. FastAPI localiza a sessão.
4. FastAPI revoga a sessão local preenchendo revoked_at.
5. FastAPI tenta encerrar a sessão no Keycloak, se aplicável.
6. FastAPI remove o cookie pdv_session_id.
7. Angular limpa estado local e redireciona para /login.
```

## 8. Cookie de sessão

O cookie deve conter apenas o identificador opaco da sessão.

Exemplo:

```http
Set-Cookie: pdv_session_id=7b50b706-87c3-40ed-9d9e-a3936c51b5fa; HttpOnly; SameSite=Lax; Path=/; Max-Age=28800
```

Configuração recomendada para desenvolvimento local:

```text
HttpOnly: true
Secure: false
SameSite: Lax
Path: /
Max-Age: 8 horas ou conforme configuração
```

Configuração recomendada para produção com HTTPS:

```text
HttpOnly: true
Secure: true
SameSite: Lax ou Strict conforme necessidade
Path: /
Max-Age: configurável
```

O Angular não deve ler o cookie diretamente.

Proibido:

```typescript
document.cookie
```

Permitido:

```typescript
this.http.get('/api/v1/auth/me', { withCredentials: true })
```

## 9. Endpoints esperados

### 9.1 POST `/api/v1/auth/login`

Autentica usuário no Keycloak e cria sessão local.

Request:

```json
{
  "username": "admin",
  "password": "admin123"
}
```

Response:

```json
{
  "user": {
    "id": "uuid-local-do-usuario",
    "keycloak_subject": "keycloak-sub",
    "username": "admin",
    "name": "Administrador",
    "roles": ["ADMIN_DONO"]
  }
}
```

Efeitos colaterais:

- cria sessão local;
- salva tokens do Keycloak vinculados à sessão;
- envia cookie HTTP-only `pdv_session_id`;
- registra `created_at`, `last_used_at`, `ip_address` e `user_agent`.

### 9.2 GET `/api/v1/auth/me`

Retorna o usuário autenticado pela sessão atual.

Response:

```json
{
  "id": "uuid-local-do-usuario",
  "keycloak_subject": "keycloak-sub",
  "username": "admin",
  "name": "Administrador",
  "roles": ["ADMIN_DONO"]
}
```

Sem sessão válida:

```http
401 Unauthorized
```

### 9.3 POST `/api/v1/auth/refresh`

Renova os tokens do Keycloak usando a sessão local.

Response:

```json
{
  "message": "Sessão renovada com sucesso."
}
```

Sem sessão válida ou refresh expirado:

```http
401 Unauthorized
```

### 9.4 POST `/api/v1/auth/logout`

Encerra a sessão local.

Response:

```json
{
  "message": "Logout realizado com sucesso."
}
```

Efeitos colaterais:

- revoga a sessão local;
- remove o cookie `pdv_session_id`;
- tenta encerrar sessão no Keycloak quando possível.

## 10. Validação do token do Keycloak

O backend deve validar os tokens emitidos pelo Keycloak.

Validações mínimas:

- assinatura;
- expiração;
- issuer;
- audience/client, se aplicável;
- subject;
- roles esperadas.

A validação de assinatura deve usar as chaves públicas do Keycloak, preferencialmente via JWKS.

O backend não deve confiar em dados enviados pelo frontend para identificar usuário ou cargos.

## 11. Usuário local mínimo

Mesmo usando Keycloak, o PDV deve ter um usuário local espelhado ou vinculado ao usuário do Keycloak.

Campos mínimos sugeridos:

```text
users
- id
- keycloak_subject
- username
- name
- email
- is_active
- created_at
- updated_at
```

Nesta spec, não é necessário implementar o CRUD completo de usuários.

Apenas deve existir o necessário para associar a sessão a um usuário local.

## 12. Variáveis de ambiente

Adicionar ao backend:

```env
KEYCLOAK_BASE_URL=http://keycloak:8080
KEYCLOAK_REALM=pdv-distribuidora
KEYCLOAK_CLIENT_ID=pdv-backend
KEYCLOAK_CLIENT_SECRET=change-me
AUTH_SESSION_COOKIE_NAME=pdv_session_id
AUTH_SESSION_COOKIE_SECURE=false
AUTH_SESSION_COOKIE_SAMESITE=lax
AUTH_SESSION_TTL_MINUTES=480
AUTH_TOKEN_ENCRYPTION_KEY=change-me
```

Essas variáveis devem ser explicitadas no Docker Compose do backend.

Segredos reais não devem ser versionados.

## 13. Keycloak esperado

Realm:

```text
pdv-distribuidora
```

Client:

```text
pdv-backend
```

Roles iniciais:

```text
ADMIN_DONO
CAIXA
```

Usuário inicial de desenvolvimento:

```text
admin
```

Com role:

```text
ADMIN_DONO
```

## 14. Frontend

O frontend deve:

- criar tela de login;
- enviar login/senha apenas para o backend;
- nunca chamar o Keycloak diretamente;
- nunca armazenar access_token, refresh_token ou id_token;
- usar `withCredentials` nas chamadas HTTP quando necessário;
- consultar `/api/v1/auth/me` ao iniciar a aplicação;
- proteger rotas privadas com AuthGuard;
- tratar erro 401 redirecionando para login;
- tratar erro 403 preparando base para permissões futuras;
- limpar estado local no logout.

## 15. Tratamento de erros

### Credenciais inválidas

```http
401 Unauthorized
```

```json
{
  "detail": "Usuário ou senha inválidos."
}
```

### Keycloak indisponível

```http
503 Service Unavailable
```

```json
{
  "detail": "Serviço de autenticação indisponível."
}
```

### Sessão ausente

```http
401 Unauthorized
```

```json
{
  "detail": "Sessão não encontrada."
}
```

### Sessão expirada

```http
401 Unauthorized
```

```json
{
  "detail": "Sessão expirada."
}
```

### Sessão revogada

```http
401 Unauthorized
```

```json
{
  "detail": "Sessão revogada."
}
```

## 16. Segurança

Regras obrigatórias:

- não salvar tokens no localStorage;
- não salvar tokens no sessionStorage;
- não retornar tokens no JSON da API;
- não registrar tokens em logs;
- cookie da sessão deve ser HTTP-only;
- sessão deve ser revogável no backend;
- refresh token deve ficar apenas no backend;
- tokens salvos no banco devem ser criptografados ou protegidos por estratégia equivalente;
- backend deve validar autenticação em toda rota protegida;
- frontend pode esconder elementos, mas autorização real será sempre no backend.

## 17. Testes esperados

### Backend

Cobrir com pytest:

- login com credenciais válidas;
- login com credenciais inválidas;
- Keycloak indisponível;
- criação de sessão local;
- cookie HTTP-only criado no login;
- `/api/v1/auth/me` com sessão válida;
- `/api/v1/auth/me` sem sessão;
- `/api/v1/auth/me` com sessão revogada;
- refresh com sessão válida;
- refresh com refresh token inválido/expirado;
- logout revoga sessão;
- logout remove cookie.

### Frontend

Cobrir:

- tela de login renderiza;
- formulário valida campos obrigatórios;
- login chama backend;
- frontend não manipula token;
- usuário autenticado acessa rota protegida;
- usuário não autenticado é redirecionado para login;
- erro 401 redireciona para login;
- logout limpa estado local.

## 18. Conceito de pronto

Esta spec estará pronta quando:

- a tela de login existir no Angular;
- o Angular enviar credenciais apenas para o FastAPI;
- o FastAPI autenticar o usuário no Keycloak;
- o Keycloak emitir os tokens;
- o FastAPI criar sessão local no banco;
- o FastAPI salvar os tokens do Keycloak vinculados à sessão;
- o navegador receber apenas cookie HTTP-only com `pdv_session_id`;
- o Angular não receber nem manipular tokens;
- `/api/v1/auth/me` retornar o usuário logado com sessão válida;
- rotas protegidas bloquearem usuários sem sessão;
- logout revogar sessão local e remover cookie;
- refresh renovar tokens quando possível;
- testes principais de backend passarem;
- testes principais de frontend passarem;
- documentação local estiver atualizada.
