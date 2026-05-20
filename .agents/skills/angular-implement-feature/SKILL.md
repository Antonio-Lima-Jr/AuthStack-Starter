---
name: angular-implement-feature
description: Implementa uma feature Angular moderna no PDV seguindo angular.dev/ai, AGENTS.md e a arquitetura frontend do projeto.
---

# Skill: Angular Implement Feature

Use esta skill quando for implementar ou alterar uma tela, componente, service, guard, interceptor, rota ou formulário Angular.

## Leitura obrigatória

1. `AGENTS.md`
2. `docs/codex/angular.md`
3. `docs/codex/angular-review.md`
4. Spec relacionada em `specs/`
5. Task relacionada em `Tasks/`

## Antes de editar

Verifique:

- versão do Angular em `frontend/package.json`;
- estrutura real em `frontend/src/app`;
- scripts disponíveis em `frontend/package.json`;
- padrão de CSS/SCSS;
- se o projeto usa Angular Material, CDK, Tailwind ou CSS puro;
- se já existem guards, interceptors, services e modelos reutilizáveis;
- contrato esperado da API FastAPI.

## Regras de implementação

### Arquitetura do PDV

- Angular nunca acessa Keycloak diretamente.
- Angular chama apenas o backend FastAPI.
- Autorização real acontece no backend.
- O frontend pode esconder menus/botões, mas não decide segurança.
- Trate 401 e 403 explicitamente.
- Telas do caixa devem ser rápidas e operáveis por teclado.

### Angular moderno

- Use componentes standalone.
- Em Angular 20+, não escreva `standalone: true`.
- Use `ChangeDetectionStrategy.OnPush`.
- Use `signals` para estado local.
- Use `computed()` para estado derivado.
- Use `set()` ou `update()` para alterar signals.
- Use `input()` e `output()` em componentes novos.
- Use `inject()` para dependências.
- Use Reactive Forms.
- Use lazy loading em rotas de feature.
- Use `@if`, `@for`, `@switch`.
- Evite `*ngIf`, `*ngFor`, `*ngSwitch` em código novo.
- Evite `ngClass` e `ngStyle`.
- Use bindings de `class` e `style`.
- Use `NgOptimizedImage` para imagens estáticas relevantes.

### Organização

Respeite:

```text
frontend/src/app/core
frontend/src/app/shared
frontend/src/app/modules
```

Dentro de `modules`, organize por feature e subfeature.

## Testes

Crie ou atualize `.spec.ts` quando:

- houver regra de exibição;
- houver transformação de estado;
- houver formulário;
- houver service HTTP;
- houver guard/interceptor;
- houver comportamento de componente relevante.

## Saída final

```md
## Angular feature implementada

### O que foi feito

### Arquivos alterados

### Contratos de API usados

### Testes executados

### Pontos de atenção
```
