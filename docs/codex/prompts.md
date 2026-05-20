# Prompts úteis para Codex — PDV Distribuidora

Observação: prompts reutilizáveis devem preferencialmente virar skills em `.agents/skills/`.
Este arquivo serve como biblioteca de textos para copiar e colar.

## 1. Verificar se o Codex entendeu o projeto

```text
Leia AGENTS.md, .codex/config.toml e docs/codex/workflow.md.
Não altere arquivos.
Resuma:
1. arquitetura do projeto;
2. regras obrigatórias;
3. fluxo de desenvolvimento;
4. comandos de teste;
5. o que não deve ser implementado na V1.
```

## 2. Planejar antes de implementar

```text
Use a skill pdv-plan-from-spec.

Leia:
- AGENTS.md
- docs/codex/workflow.md
- docs/specs/<arquivo>.md
- docs/Tasks/<arquivo>.md

Não altere arquivos.
Crie um plano de implementação com:
- objetivo;
- arquivos afetados;
- etapas;
- riscos;
- testes;
- fora de escopo.
```

## 3. Implementar uma task

```text
Use a skill pdv-implement-task.

Implemente docs/Tasks/<arquivo>.md com base em docs/specs/<arquivo>.md.

Restrições:
- siga AGENTS.md;
- mantenha o backend como fonte da verdade;
- não faça o Angular chamar Keycloak;
- não implemente V2;
- crie/atualize testes quando aplicável;
- revise o diff ao final.

Pronto quando:
- critérios de aceite da task forem cumpridos;
- testes relevantes passarem;
- diff for revisado.
```

## 4. Revisar diff

```text
Use a skill pdv-review-diff.

Leia:
- AGENTS.md
- docs/codex/code-review.md
- spec/task relacionadas

Revise o diff atual e classifique:
- problemas críticos;
- problemas importantes;
- sugestões;
- testes recomendados.
```

## 5. Debug com VS Code e container

```text
Use a skill pdv-debug-vscode-container.

Verifique por que não consigo fazer attach do VS Code no backend em Docker.
Analise:
- docker/docker-compose.yml
- docker/docker-compose.debug.yml
- .vscode/launch.json
- .vscode/tasks.json

Não reestruture o projeto inteiro.
Aponte a causa provável e a menor correção.
```
