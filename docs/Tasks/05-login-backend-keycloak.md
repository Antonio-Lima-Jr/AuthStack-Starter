# TASKS 05 — Login via Backend usando Keycloak

## Objetivo da etapa

Implementar autenticação no PDV usando o fluxo:

```text
Angular → FastAPI → Keycloak
```

Decisão final:

- Keycloak emite os tokens OIDC/JWT.
- FastAPI gerencia a sessão local.
- Angular não acessa Keycloak diretamente.
- Angular não recebe access_token, refresh_token ou id_token.
- Browser recebe apenas um cookie HTTP-only com `pdv_session_id`.
- FastAPI salva e gerencia os tokens do Keycloak no backend.

---

## Backend

### Task 1 — Criar módulo backend de autenticação

Criar estrutura:

```text
backend/app/modules/auth/
  router.py
  service.py
  schemas.py
  models.py
  repository.py
```

Conceito de pronto:

- módulo `auth` criado;
- router registrado na aplicação;
- prefixo interno `/v1/auth` funcionando e acesso público via `/api/v1/auth`;
- estrutura segue o padrão modular do backend;
- aplicação continua subindo sem erro.

---

### Task 2 — Criar schemas de autenticação

Criar schemas em:

```text
backend/app/modules/auth/schemas.py
```

Schemas mínimos:

```text
LoginRequest
AuthenticatedUserResponse
LoginResponse
MessageResponse
```

Conceito de pronto:

- `LoginRequest` recebe `username` e `password`;
- resposta de login não retorna tokens;
- senha nunca aparece em response;
- schemas possuem tipagem clara;
- validações básicas estão implementadas.

---

### Task 3 — Configurar variáveis de autenticação

Adicionar configurações em:

```text
backend/app/core/config.py
```

Variáveis necessárias:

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

Conceito de pronto:

- variáveis carregadas pelo backend;
- variáveis obrigatórias validam erro de configuração;
- Docker Compose injeta essas variáveis explicitamente;
- segredos reais não são versionados.

---

### Task 4 — Criar cliente Keycloak no backend

Criar:

```text
backend/app/core/keycloak.py
```

Responsabilidades:

- autenticar usuário por username/password;
- renovar tokens usando refresh token;
- encerrar sessão/logout quando possível;
- obter ou validar dados do usuário;
- buscar chaves públicas/JWKS para validação;
- tratar credenciais inválidas;
- tratar Keycloak indisponível.

Conceito de pronto:

- login no Keycloak implementado;
- refresh no Keycloak implementado;
- tratamento de erros implementado;
- tokens não são logados;
- testes unitários com mock do Keycloak criados.

---

### Task 5 — Criar modelo de sessão local

Criar modelo para sessões de autenticação.

Sugestão:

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

Conceito de pronto:

- modelo criado;
- migration criada;
- tabela criada no PostgreSQL local;
- sessão possui identificador opaco;
- sessão pode ser revogada;
- tokens não ficam expostos em logs.

---

### Task 6 — Criar repositório de sessão

Criar operações em:

```text
backend/app/modules/auth/repository.py
```

Operações mínimas:

```text
create_session
get_session_by_id
update_session_tokens
mark_session_as_used
revoke_session
revoke_user_sessions
```

Conceito de pronto:

- sessão pode ser criada;
- sessão pode ser consultada pelo ID;
- sessão pode ser atualizada após refresh;
- sessão pode ser revogada no logout;
- testes unitários do repository criados.

---

### Task 7 — Implementar criptografia/proteção dos tokens salvos

Criar estratégia para proteger tokens do Keycloak salvos no banco.

Pode ser implementado em:

```text
backend/app/core/security.py
```

Responsabilidades:

- criptografar access_token;
- criptografar refresh_token;
- descriptografar tokens apenas quando necessário;
- nunca imprimir tokens em logs.

Conceito de pronto:

- tokens não são salvos em texto puro, salvo decisão técnica documentada para desenvolvimento;
- chave vem de variável de ambiente;
- testes validam criptografia/descriptografia;
- logs não exibem tokens.

---

### Task 8 — Criar usuário local mínimo ou vínculo com Keycloak

Criar ou reaproveitar modelo de usuário local.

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

Conceito de pronto:

- usuário local pode ser vinculado ao `sub` do Keycloak;
- login cria ou sincroniza usuário local mínimo;
- sessão referencia o usuário local;
- CRUD completo de usuários não é implementado nesta etapa.

---

### Task 9 — Implementar POST `/api/v1/auth/login`

Criar endpoint de login.

Fluxo:

```text
1. Recebe username/password.
2. Chama Keycloak.
3. Recebe tokens.
4. Valida resposta.
5. Cria/sincroniza usuário local mínimo.
6. Cria sessão local.
7. Salva tokens vinculados à sessão.
8. Envia cookie HTTP-only com pdv_session_id.
9. Retorna dados básicos do usuário.
```

Conceito de pronto:

- endpoint funcional;
- retorna 200 com usuário em caso de sucesso;
- não retorna tokens no body;
- cria sessão local;
- envia cookie `pdv_session_id` HTTP-only;
- retorna 401 para credenciais inválidas;
- retorna 503 para Keycloak indisponível;
- teste automatizado criado.

---

### Task 10 — Criar dependência `get_current_session`

Criar dependência reutilizável para carregar sessão atual a partir do cookie.

Responsabilidades:

- ler `pdv_session_id` do cookie;
- buscar sessão no banco;
- validar se existe;
- validar se não foi revogada;
- validar expiração da sessão;
- atualizar `last_used_at`, se aplicável.

Conceito de pronto:

- dependência retorna sessão válida;
- lança 401 para sessão ausente;
- lança 401 para sessão inválida;
- lança 401 para sessão revogada;
- testes automatizados criados.

---

### Task 11 — Criar dependência `get_current_user`

Criar dependência reutilizável para retornar usuário autenticado.

Responsabilidades:

- usar `get_current_session`;
- validar access token do Keycloak;
- renovar token se expirado e refresh válido;
- carregar usuário local;
- retornar usuário autenticado para rotas protegidas.

Conceito de pronto:

- pode ser usada em qualquer rota protegida;
- retorna dados do usuário atual;
- renova token quando necessário;
- falha com 401 quando sessão/token não for válido;
- testes automatizados criados.

---

### Task 12 — Implementar GET `/api/v1/auth/me`

Criar endpoint para retornar usuário logado.

Conceito de pronto:

- retorna usuário quando sessão é válida;
- não retorna tokens;
- retorna 401 sem sessão;
- retorna 401 com sessão revogada;
- atualiza `last_used_at`, se aplicável;
- teste automatizado criado.

---

### Task 13 — Implementar POST `/api/v1/auth/refresh`

Criar endpoint para renovar tokens da sessão atual.

Fluxo:

```text
1. Lê pdv_session_id do cookie.
2. Busca sessão local.
3. Descriptografa refresh_token.
4. Chama Keycloak.
5. Recebe novos tokens.
6. Atualiza sessão local.
7. Mantém ou rotaciona session_id conforme decisão técnica.
8. Retorna mensagem de sucesso.
```

Conceito de pronto:

- refresh funciona com sessão válida;
- tokens antigos são substituídos;
- refresh inválido retorna 401;
- sessão revogada retorna 401;
- tokens não são retornados no body;
- teste automatizado criado.

---

### Task 14 — Implementar POST `/api/v1/auth/logout`

Criar endpoint de logout.

Fluxo:

```text
1. Lê pdv_session_id do cookie.
2. Revoga sessão local.
3. Tenta encerrar sessão no Keycloak, se possível.
4. Remove cookie do navegador.
5. Retorna mensagem de sucesso.
```

Conceito de pronto:

- sessão local recebe `revoked_at`;
- cookie é removido;
- logout funciona mesmo se a sessão já estiver inválida;
- tokens não são logados;
- teste automatizado criado.

---

### Task 15 — Criar rota protegida de validação

Criar ou adaptar uma rota simples protegida por `get_current_user`.

Exemplo:

```text
GET /api/v1/auth/protected-check
```

Conceito de pronto:

- rota retorna sucesso para usuário autenticado;
- rota retorna 401 sem sessão;
- rota comprova que a dependência de autenticação funciona;
- pode ser removida depois, se não fizer sentido manter.

---

## Frontend

### Task 16 — Criar tela de login

Criar módulo/tela:

```text
frontend/src/app/modules/login/
```

Conceito de pronto:

- rota `/login` existe;
- tela possui campos usuário e senha;
- tela possui botão entrar;
- valida campos obrigatórios;
- exibe mensagem de erro para credenciais inválidas;
- design responsivo mínimo.

---

### Task 17 — Criar AuthService

Criar:

```text
frontend/src/app/core/auth/auth.service.ts
```

Métodos mínimos:

```typescript
login()
logout()
me()
refresh()
isAuthenticated()
```

Conceito de pronto:

- serviço chama apenas o backend;
- serviço não chama o Keycloak;
- serviço não salva tokens;
- serviço usa `withCredentials` quando necessário;
- serviço mantém estado básico do usuário logado.

---

### Task 18 — Criar modelos de autenticação no frontend

Criar:

```text
frontend/src/app/core/auth/auth.models.ts
```

Modelos mínimos:

```typescript
LoginRequest
AuthenticatedUser
LoginResponse
MessageResponse
```

Conceito de pronto:

- modelos refletem respostas do backend;
- não existe campo `access_token`;
- não existe campo `refresh_token`;
- não existe manipulação de token no frontend.

---

### Task 19 — Criar estado de autenticação

Implementar controle simples do usuário autenticado.

Conceito de pronto:

- aplicação sabe quando usuário está logado;
- dados do usuário ficam disponíveis para layout/menu;
- recarregar a página chama `/api/v1/auth/me`;
- estado é limpo no logout;
- nenhum token é salvo no estado.

---

### Task 20 — Criar AuthGuard

Criar:

```text
frontend/src/app/core/guards/auth.guard.ts
```

Conceito de pronto:

- rotas privadas bloqueiam usuário não autenticado;
- usuário não autenticado é redirecionado para `/login`;
- usuário autenticado acessa dashboard ou rota protegida;
- guard usa `AuthService.me()` ou estado carregado por bootstrap.

---

### Task 21 — Criar HTTP interceptor

Criar interceptor para tratamento de autenticação.

Responsabilidades:

- garantir envio de cookies quando necessário;
- tratar erro 401;
- redirecionar para `/login` em sessão inválida;
- preparar tratamento de 403 para permissões futuras.

Conceito de pronto:

- interceptor não injeta Authorization Bearer;
- interceptor não lê token;
- erro 401 redireciona corretamente;
- erro 403 não derruba a aplicação indevidamente.

---

### Task 22 — Implementar fluxo de logout no frontend

Adicionar ação de logout no layout principal ou área autenticada.

Conceito de pronto:

- botão de sair chama `/api/v1/auth/logout`;
- estado local é limpo;
- usuário volta para `/login`;
- cookie é removido pelo backend.

---

## Docker, Nginx e Keycloak

### Task 23 — Validar configuração do Keycloak local

Garantir que o ambiente local possua:

```text
realm: pdv-distribuidora
client: pdv-backend
roles:
  - ADMIN_DONO
  - CAIXA
```

Conceito de pronto:

- Keycloak sobe no Docker Compose;
- realm esperado existe;
- client esperado existe;
- roles iniciais existem;
- usuário admin de desenvolvimento existe;
- backend autentica contra o Keycloak.

---

### Task 24 — Ajustar Docker Compose/env do backend

Garantir que o serviço backend receba explicitamente as variáveis de autenticação.

Conceito de pronto:

- variáveis de Keycloak presentes no compose;
- variáveis de cookie/sessão presentes no compose;
- segredo real não é commitado;
- ambiente local sobe com `docker compose up --build`.

---

### Task 25 — Validar roteamento com Nginx

Considerando Nginx como proxy reverso, validar rotas esperadas:

```text
/       → Angular
/api    → FastAPI
```

Conceito de pronto:

- login funciona via rota pública da aplicação;
- cookie é válido para chamadas `/api`;
- CORS não bloqueia fluxo local;
- em ambiente com mesmo host, Angular e API funcionam sem expor Keycloak ao frontend.

---

## Testes e qualidade

### Task 26 — Criar testes backend de login

Cobrir:

- login com credenciais válidas;
- login com credenciais inválidas;
- Keycloak indisponível;
- criação de sessão local;
- criação de cookie HTTP-only;
- resposta sem tokens.

Conceito de pronto:

- testes passam com pytest;
- testes unitários usam mock do Keycloak;
- tokens não aparecem em snapshot/log.

---

### Task 27 — Criar testes backend de sessão

Cobrir:

- sessão válida;
- sessão ausente;
- sessão revogada;
- sessão expirada;
- atualização de `last_used_at`;
- dependências `get_current_session` e `get_current_user`.

Conceito de pronto:

- testes passam;
- dependências podem ser reutilizadas por rotas futuras;
- falhas retornam 401 corretamente.

---

### Task 28 — Criar testes backend de refresh/logout

Cobrir:

- refresh com sucesso;
- refresh com token expirado;
- refresh com sessão revogada;
- logout revogando sessão;
- logout removendo cookie;
- logout sem sessão válida.

Conceito de pronto:

- testes passam;
- comportamento é previsível;
- sessão fica revogada após logout.

---

### Task 29 — Criar testes frontend básicos

Cobrir:

- LoginComponent;
- AuthService;
- AuthGuard;
- HTTP interceptor;
- fluxo de logout.

Conceito de pronto:

- testes rodam com comando padrão do frontend;
- login chama backend;
- frontend não manipula tokens;
- erro 401 redireciona para login.

---

## Documentação

### Task 30 — Atualizar README de desenvolvimento

Documentar:

- como subir ambiente local;
- URL da aplicação;
- usuário inicial de desenvolvimento;
- fluxo Angular → FastAPI → Keycloak;
- decisão de sessão stateful no backend;
- proibição de tokens no frontend;
- variáveis de ambiente necessárias.

Conceito de pronto:

- novo desenvolvedor entende como logar;
- decisão arquitetural está registrada;
- instruções não expõem segredos reais;
- README está coerente com Docker Compose local.

---

## Conceito de pronto geral da etapa 05

A etapa estará pronta quando:

- Angular tiver tela de login funcional;
- Angular chamar apenas o FastAPI;
- FastAPI autenticar no Keycloak;
- Keycloak emitir os tokens;
- FastAPI criar sessão local no banco;
- tokens ficarem apenas no backend;
- navegador receber somente `pdv_session_id` em cookie HTTP-only;
- `/api/v1/auth/me` funcionar;
- `/api/v1/auth/refresh` funcionar;
- `/api/v1/auth/logout` funcionar;
- rota protegida bloquear usuário sem sessão;
- testes principais de backend passarem;
- testes principais de frontend passarem;
- documentação local estiver atualizada.
