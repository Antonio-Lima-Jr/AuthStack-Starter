---
name: pdv-implement-task
description: Implementa uma task do PDV com base em AGENTS.md, specs, Tasks, testes e revisão do diff.
---

# Skill: PDV Implement Task

Use esta skill quando for implementar um arquivo de task em `Tasks/`.

## Entrada esperada

- `AGENTS.md`
- `specs/XX-*.md`
- `Tasks/XX-*.md`

## Procedimento obrigatório

1. Leia `AGENTS.md`.
2. Leia `docs/codex/workflow.md`.
3. Leia a spec relacionada.
4. Leia a task relacionada.
5. Resuma o objetivo da task.
6. Liste arquivos prováveis que serão alterados.
7. Implemente em pequenos passos.
8. Atualize ou crie testes.
9. Rode comandos relevantes disponíveis.
10. Revise o diff.
11. Entregue resumo final.

## Regras de implementação

### Backend

- Router não deve conter regra de negócio.
- Service concentra regra de negócio.
- Repository concentra persistência.
- Schemas Pydantic ficam em `schemas.py`.
- Models SQLAlchemy ficam em `models.py`.
- Autorização real deve estar no backend.
- Ações sensíveis devem chamar ou prever auditoria.

### Frontend

- Não acessar Keycloak diretamente.
- Usar services/interceptors/guards em `core`.
- Componentes reutilizáveis ficam em `shared`.
- Features ficam em `modules`.
- Erros 401/403 devem ser tratados.

### Docker

- Compose principal em `docker/docker-compose.yml`.
- `.env` em `docker/.env`.
- Variáveis de ambiente explícitas por serviço.
- Debug separado em `docker/docker-compose.debug.yml`.

## Saída final

```md
## Implementação concluída

### O que foi feito
...

### Arquivos alterados
...

### Testes executados
...

### Pendências
...

### Próximo passo recomendado
...
```
