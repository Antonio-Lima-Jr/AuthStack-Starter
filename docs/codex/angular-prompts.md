# Prompts Angular para Codex

## 1. Verificar setup Angular

```text
Leia AGENTS.md, docs/codex/angular.md e frontend/package.json.

Não altere arquivos.

Resuma:
1. versão do Angular;
2. scripts disponíveis;
3. estrutura real do frontend;
4. padrões existentes;
5. ajustes recomendados para alinhar com Angular moderno.
```

## 2. Implementar tela Angular

```text
Use a skill angular-implement-feature.

Implemente a tela <NOME_DA_TELA> com base na spec <SPEC> e task <TASK>.

Regras:
- Angular não chama Keycloak.
- Chame apenas o backend FastAPI.
- Use standalone component.
- Use OnPush.
- Use signals/computed para estado local.
- Use Reactive Forms se houver formulário.
- Use @if/@for/@switch.
- Trate loading, empty, error, 401 e 403.
- Crie testes quando aplicável.
```

## 3. Criar service de API

```text
Use a skill angular-api-integration.

Crie/ajuste o service Angular para <RECURSO>.

Regras:
- Chamar somente /api/...;
- Não conhecer Keycloak;
- Não salvar token;
- Tipar DTOs;
- Evitar any;
- Tratar erros de forma consistente;
- Criar testes com mock HTTP.
```

## 4. Revisar Angular

```text
Use a skill angular-review-feature.

Revise o diff em frontend/ usando:
- AGENTS.md
- docs/codex/angular.md
- docs/codex/angular-review.md

Classifique problemas críticos, importantes e sugestões.
```

## 5. Modernizar componente antigo

```text
Leia o componente <CAMINHO>.

Planeje uma modernização gradual para:
- standalone component;
- OnPush;
- inject();
- signals/computed;
- input()/output();
- @if/@for/@switch;
- Reactive Forms, se aplicável.

Não altere arquivos ainda. Primeiro mostre o plano e riscos.
```
