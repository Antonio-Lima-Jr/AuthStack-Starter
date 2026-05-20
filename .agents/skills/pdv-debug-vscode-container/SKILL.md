---
name: pdv-debug-vscode-container
description: Diagnostica e orienta debug do backend FastAPI em container Docker usando VS Code e debugpy.
---

# Skill: PDV Debug VS Code Container

Use esta skill quando houver problema para depurar o backend no VS Code usando Docker.

## Objetivo

Garantir que o backend FastAPI consiga rodar em modo debug e aceitar attach do VS Code.

## Verificações

1. Existe `docker/docker-compose.yml`?
2. Existe `docker/docker-compose.debug.yml`?
3. O serviço backend expõe a porta de debug?
4. O comando do backend em modo debug usa `debugpy`?
5. O VS Code tem configuração em `.vscode/launch.json`?
6. O mapeamento de paths está correto?
7. O volume monta o código local dentro do container?
8. A porta do debug não está em conflito?
9. O backend inicia antes do attach?
10. As variáveis de ambiente estão explícitas?

## Exemplo conceitual de comando debugpy

```bash
python -m debugpy --listen 0.0.0.0:5678 -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## Saída esperada

```md
## Diagnóstico de debug

### Problema encontrado
...

### Causa provável
...

### Correção recomendada
...

### Arquivos a ajustar
...
```
