# Workflow Codex + VS Code — PDV Distribuidora

## 1. Fluxo padrão

Use este fluxo para qualquer task que altere código.

```text
Spec -> Task -> Plano -> Implementação -> Testes -> Revisão -> Ajustes -> Commit
```

## 2. Antes de implementar

Peça ao Codex:

```text
Leia AGENTS.md, docs/codex/workflow.md, a spec e a task.
Não altere arquivos ainda.
Primeiro gere um plano com arquivos afetados, riscos e testes.
```

## 3. Durante a implementação

Boas práticas:

- uma task por vez;
- diff pequeno;
- não misturar backend e frontend sem necessidade;
- não implementar V2 junto com V1;
- criar testes junto da regra de negócio;
- revisar antes de aceitar.

## 4. Depois da implementação

Peça:

```text
Revise o diff usando docs/codex/code-review.md.
Aponte problemas críticos, problemas importantes, sugestões e testes faltantes.
```

## 5. Uso no VS Code

No VS Code, prefira:

- abrir a raiz do repositório;
- usar a extensão do Codex na sidebar;
- mencionar arquivos específicos quando necessário;
- revisar o diff antes de aceitar;
- usar as tasks do VS Code para rodar Docker, backend e frontend;
- usar attach do debugpy para depurar o backend em container.

## 6. Padrão de prompts

Um bom pedido para Codex deve conter:

- objetivo;
- contexto;
- arquivos/specs/tasks;
- restrições;
- critérios de pronto.

Exemplo:

```text
Implemente Tasks/03-backend-fastapi-base.md com base em specs/03-backend-fastapi-base.md.

Restrições:
- siga AGENTS.md;
- não altere frontend;
- não implemente auth completa ainda;
- crie healthcheck;
- adicione testes básicos.

Pronto quando:
- pytest passar;
- endpoint /health responder;
- docker compose config não falhar.
```

## 7. Fluxo específico para Angular

Ao implementar frontend:

1. Leia `docs/codex/angular.md`.
2. Verifique `frontend/package.json`.
3. Verifique a estrutura real de `frontend/src/app`.
4. Identifique se a alteração pertence a:
   - `core`;
   - `shared`;
   - `modules/<feature>`.
5. Planeje componentes, services, rotas, guards/interceptors e testes.
6. Implemente com Angular moderno:
   - standalone;
   - OnPush;
   - signals;
   - computed;
   - inject;
   - Reactive Forms;
   - control flow moderno.
7. Rode, quando existirem:
   - `npm test`;
   - `npm run lint`;
   - `npm run build`.
8. Revise com `docs/codex/angular-review.md`.
