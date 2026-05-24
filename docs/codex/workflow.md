# Workflow Codex — AuthStack Starter

Use este fluxo para alterações relevantes:

```text
Contexto -> Plano -> Implementação -> Testes -> Revisão
```

Antes de alterar código:

1. Leia `AGENTS.md`.
2. Leia a spec ou task relacionada em `docs/`.
3. Identifique arquivos afetados e riscos.

Depois de alterar código, tente rodar os comandos disponíveis:

```bash
cd backend && pytest
cd backend && ruff check .
cd frontend && npm test
docker compose -f docker/docker-compose.yml config
```
