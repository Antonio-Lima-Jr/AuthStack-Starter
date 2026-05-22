# VS Code — Configuração recomendada para o PDV

## 1. Extensões recomendadas

Este kit inclui `.vscode/extensions.json` com sugestões para:

- Python;
- Pylance;
- Ruff;
- Angular;
- Docker;
- YAML;
- TOML;
- EditorConfig;
- Codex.

## 2. Tasks disponíveis

Este kit inclui `.vscode/tasks.json` com comandos para:

- subir Docker Compose;
- subir Docker em modo debug;
- validar Compose;
- rodar pytest;
- rodar lint backend;
- rodar build frontend;
- rodar lint frontend.

Ajuste os comandos conforme os scripts reais do projeto forem surgindo.

## 3. Debug backend em container

O arquivo `.vscode/launch.json` inclui um attach para `debugpy` na porta `5678`.

O container backend precisa iniciar com algo semelhante a:

```bash
python -m debugpy --listen 0.0.0.0:5678 -m uvicorn app.main:app --host 0.0.0.0 --port 18080 --reload
```

## 4. Path mapping

A configuração assume:

```text
localRoot: ${workspaceFolder}/backend
remoteRoot: /app
```

Se o Dockerfile usar outro diretório dentro do container, ajuste o `remoteRoot`.

## 5. Fluxo sugerido

1. Rodar task `docker: up debug`.
2. Esperar backend iniciar.
3. Iniciar debug `Python: Attach FastAPI backend in Docker`.
4. Colocar breakpoints.
5. Fazer chamadas HTTP pela aplicação ou via curl.
