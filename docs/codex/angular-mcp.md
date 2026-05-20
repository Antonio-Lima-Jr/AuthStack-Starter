# Angular CLI MCP no VS Code

A documentação oficial do Angular informa que o Angular CLI inclui um servidor MCP experimental para permitir que agentes interajam com o Angular CLI.

Este kit adiciona:

```text
.vscode/mcp.json
```

Com:

```json
{
  "servers": {
    "angular-cli": {
      "command": "npx",
      "args": ["-y", "@angular/cli", "mcp", "--read-only"]
    }
  }
}
```

## Por que read-only?

O modo read-only é mais seguro para começar.

Ele permite ao agente consultar informações e boas práticas sem executar ferramentas que alteram o projeto via MCP.

O Codex ainda pode editar arquivos normalmente quando você pedir.

## Ferramentas úteis do Angular CLI MCP

Quando disponível, use para:

- buscar documentação oficial;
- obter boas práticas;
- encontrar exemplos oficiais;
- listar projetos Angular do workspace;
- apoiar modernização;
- rodar ferramentas de teste/build se você decidir habilitar ferramentas experimentais.

## Quando remover `--read-only`

Só remova `--read-only` se você quiser permitir que o agente use ferramentas MCP que podem alterar ou executar ações no workspace.

Para este projeto, a recomendação inicial é manter read-only.
