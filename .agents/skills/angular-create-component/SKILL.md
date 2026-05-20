---
name: angular-create-component
description: Cria componentes Angular modernos para o PDV com signals, OnPush, acessibilidade e testes.
---

# Skill: Angular Create Component

Use esta skill para criar componente novo no frontend.

## Procedimento

1. Leia `AGENTS.md`.
2. Leia `docs/codex/angular.md`.
3. Verifique a versão do Angular.
4. Identifique o módulo/feature correto.
5. Crie o componente pequeno e focado.
6. Use `ChangeDetectionStrategy.OnPush`.
7. Use `input()` e `output()` se houver entradas/saídas.
8. Use `signals` e `computed()` se houver estado.
9. Use template simples.
10. Crie `.spec.ts` quando houver comportamento relevante.

## Convenções

- Nome de arquivo em kebab-case.
- Teste com `.spec.ts`.
- Arquivos relacionados juntos.
- Selector com prefixo do projeto, se definido no `angular.json`.
- Não usar prefixo `ng`.

## Evite

- Componentes grandes demais.
- Lógica complexa no template.
- `ngClass` e `ngStyle`.
- `@Input()` e `@Output()` em componente novo, salvo consistência local.
- Injeção por construtor em código novo.
- `standalone: true` em Angular 20+.
