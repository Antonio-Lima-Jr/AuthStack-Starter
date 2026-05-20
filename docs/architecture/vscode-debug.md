# Debug Com VS Code

O backend deve permitir attach do VS Code quando executado em modo debug no
container.

## Premissas

- Usar `debugpy` no backend em modo debug.
- Expor a porta `5678`.
- Mapear o código local `backend/` para o caminho do container.
- Manter a execução normal separada da execução em debug.

As configurações finais ficam em `.vscode/` e `.devcontainer/` nas próximas
etapas da estrutura.
