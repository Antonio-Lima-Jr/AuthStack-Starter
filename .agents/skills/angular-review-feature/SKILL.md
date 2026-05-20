---
name: angular-review-feature
description: Revisa uma alteração Angular do PDV com foco em arquitetura, segurança, acessibilidade e boas práticas modernas.
---

# Skill: Angular Review Feature

Use esta skill para revisar qualquer diff em `frontend/`.

## Documentos

Leia:

- `AGENTS.md`
- `docs/codex/angular.md`
- `docs/codex/angular-review.md`

## Checklist

### Projeto PDV

- [ ] O frontend não chama Keycloak diretamente?
- [ ] O frontend usa o backend FastAPI para auth e dados?
- [ ] A autorização real está no backend?
- [ ] O frontend apenas esconde/exibe elementos conforme permissões?
- [ ] 401 e 403 são tratados?
- [ ] Não há secrets em `environment.ts`?
- [ ] Não há token sensível em `localStorage`?

### Angular

- [ ] Componentes novos são standalone?
- [ ] Em Angular 20+, não foi adicionado `standalone: true`?
- [ ] Componentes novos usam `ChangeDetectionStrategy.OnPush`?
- [ ] Estado local usa signals?
- [ ] Estado derivado usa `computed()`?
- [ ] Signals não usam `mutate()`?
- [ ] Dependências usam `inject()`?
- [ ] Formulários de negócio usam Reactive Forms?
- [ ] Rotas de feature usam lazy loading?
- [ ] Templates usam `@if`, `@for`, `@switch`?
- [ ] Templates evitam lógica complexa?
- [ ] Código evita `ngClass` e `ngStyle`?
- [ ] Componentes estão pequenos e focados?

### Acessibilidade e UX

- [ ] Elementos interativos têm texto/label claro?
- [ ] Modais gerenciam foco?
- [ ] A navegação por teclado funciona para fluxo de caixa?
- [ ] Estados de loading, erro e vazio são claros?
- [ ] Contraste e legibilidade estão adequados?

### Testes

- [ ] Existem testes `.spec.ts` quando aplicável?
- [ ] Services HTTP foram testados/mocados?
- [ ] Guards/interceptors foram testados quando alterados?
- [ ] Formulários têm testes de validação quando houver regra relevante?

## Saída

```md
## Revisão Angular

Status: aprovado | aprovado com ressalvas | não aprovado

### Problemas críticos

### Problemas importantes

### Sugestões

### Testes recomendados
```
