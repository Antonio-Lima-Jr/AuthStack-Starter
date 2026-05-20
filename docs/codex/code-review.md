# Guia de Code Review — PDV Distribuidora

Use este documento para revisar diffs criados pelo Codex ou por humanos.

## 1. Arquitetura

- [ ] O backend continua sendo a fonte da verdade?
- [ ] O frontend continua sem chamar Keycloak diretamente?
- [ ] O fluxo `Angular -> FastAPI -> Keycloak` foi preservado?
- [ ] A autorização real está no backend?
- [ ] Router não contém regra de negócio?
- [ ] Service contém regra de negócio?
- [ ] Repository contém persistência?
- [ ] Impressão está desacoplada da venda?
- [ ] Fiscal continua plugável?
- [ ] A implementação não trouxe escopo de V2 sem necessidade?

## 2. Segurança

- [ ] Não há secrets hardcoded?
- [ ] Tokens sensíveis não foram colocados em localStorage?
- [ ] Rotas protegidas validam sessão/permissão?
- [ ] Ações sensíveis geram auditoria?
- [ ] Erros 401 e 403 são tratados corretamente?
- [ ] Entradas do usuário são validadas?

## 3. Banco de dados

- [ ] Entidades principais usam UUID quando previsto?
- [ ] Entidades principais possuem `company_id` e `branch_id` quando aplicável?
- [ ] Entidades principais possuem timestamps?
- [ ] Migrations são reversíveis quando possível?
- [ ] Não há perda de dados desnecessária?
- [ ] Sync futura foi considerada quando aplicável?

## 4. Backend

- [ ] Schemas Pydantic estão claros?
- [ ] Services são testáveis?
- [ ] Repositories não escondem regra de negócio?
- [ ] Exceptions são tratadas de forma consistente?
- [ ] Testes cobrem regras principais?

## 5. Frontend

- [ ] Feature está no módulo correto?
- [ ] Serviços globais estão em `core`?
- [ ] Componentes reutilizáveis estão em `shared`?
- [ ] Permissões visuais não substituem backend?
- [ ] Telas são responsivas?
- [ ] Fluxo do caixa continua rápido?

## 6. Docker e VS Code

- [ ] Compose principal está em `docker/docker-compose.yml`?
- [ ] `.env` está em `docker/.env`?
- [ ] Variáveis de ambiente estão explícitas?
- [ ] Debug via VS Code continua funcional?
- [ ] Nginx está coerente como proxy reverso?
- [ ] Healthchecks existem quando fazem sentido?

## 7. Testes

- [ ] Backend: `pytest`
- [ ] Backend: lint/typecheck quando disponíveis
- [ ] Frontend: testes/lint/build quando disponíveis
- [ ] Docker: `docker compose config`
- [ ] Testes novos foram adicionados para regra nova?

## 8. Classificação

### Crítico

Bloqueia merge/aceite:

- falha de segurança;
- quebra de auth/autorização;
- perda de dados;
- frontend chamando Keycloak;
- regra sensível apenas no frontend;
- testes principais quebrando.

### Importante

Deve corrigir antes de continuar:

- acoplamento ruim;
- task grande demais;
- falta de teste relevante;
- código difícil de manter;
- migration incompleta.

### Sugestão

Pode virar próxima melhoria:

- nome melhor;
- organização;
- melhoria de UX;
- refatoração pequena.

## 9. Revisão Angular específica

Para qualquer diff em `frontend/`, também use:

```text
docs/codex/angular-review.md
```

Pontos críticos:

- Angular não pode chamar Keycloak diretamente.
- Não pode haver token sensível em localStorage.
- Não pode haver secret em environment.
- Código novo deve preferir Angular moderno.
- Telas do PDV devem ser rápidas, acessíveis e operáveis por teclado.
