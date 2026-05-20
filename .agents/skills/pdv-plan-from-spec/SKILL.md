---
name: pdv-plan-from-spec
description: Planeja a implementação de uma spec do PDV em etapas pequenas antes de codar.
---

# Skill: PDV Plan From Spec

Use esta skill quando o usuário pedir para transformar uma spec em plano de implementação ou antes de iniciar uma task complexa.

## Entrada esperada

- `AGENTS.md`
- Uma spec em `specs/`
- Opcionalmente uma task em `Tasks/`

## Procedimento

1. Leia `AGENTS.md`.
2. Leia `docs/codex/workflow.md`.
3. Leia a spec indicada.
4. Se existir, leia a task indicada.
5. Identifique:
   - objetivo;
   - escopo V1;
   - fora de escopo;
   - módulos afetados;
   - riscos;
   - dependências.
6. Crie um plano em etapas pequenas.
7. Não edite arquivos durante o planejamento, a menos que o usuário peça explicitamente.

## Saída esperada

```md
## Plano de implementação

### Objetivo
...

### Arquivos provavelmente afetados
...

### Etapas
1. ...
2. ...
3. ...

### Riscos
...

### Testes necessários
...

### Fora de escopo
...
```

## Regras específicas do PDV

- Não planeje emissão fiscal real na V1 inicial.
- Não planeje TEF ou Pix automático na V1 inicial.
- Respeite `Angular -> FastAPI -> Keycloak`.
- Autorização sensível sempre no backend.
- Toda ação sensível deve prever auditoria.
