---
name: pdv-review-diff
description: Revisa alterações do PDV contra AGENTS.md, specs, tasks, segurança, arquitetura e testes.
---

# Skill: PDV Review Diff

Use esta skill antes de aceitar um diff, commit ou PR.

## Procedimento

1. Leia `AGENTS.md`.
2. Leia `docs/codex/code-review.md`.
3. Leia a spec e task relacionadas, se informadas.
4. Revise o diff atual.
5. Classifique problemas por gravidade.
6. Sugira correções objetivas.

## Checklist obrigatório

- O backend continua sendo a fonte da verdade?
- O frontend continua sem chamar Keycloak diretamente?
- A autorização real está no backend?
- Ações sensíveis geram ou preveem auditoria?
- Há regra de negócio indevida no router?
- Há acesso direto ao banco fora do repository?
- Há secrets hardcoded?
- Docker Compose continua em `docker/docker-compose.yml`?
- `.env` continua em `docker/.env`?
- O debug via VS Code continua possível?
- A implementação ficou dentro da task?
- Foram criados/atualizados testes quando necessário?
- Alguma funcionalidade de V2 entrou indevidamente?

## Saída esperada

```md
## Revisão do diff

Status: aprovado | aprovado com ressalvas | não aprovado

### Problemas críticos
...

### Problemas importantes
...

### Sugestões
...

### Testes recomendados
...
```
