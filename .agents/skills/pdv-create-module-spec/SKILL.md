---
name: pdv-create-module-spec
description: Cria uma spec e uma lista de tasks para um módulo do PDV.
---

# Skill: PDV Create Module Spec

Use esta skill quando o usuário quiser criar a spec de um módulo novo ou detalhar uma etapa da V1.

## Módulos comuns

- auth
- users
- roles
- products
- inventory
- cash_register
- sales
- payments
- delivery
- customers
- containers
- printing
- fiscal
- backup
- sync
- reports

## Estrutura da spec

```md
# Spec XX — Nome do módulo

## 1. Objetivo

## 2. Escopo da V1

## 3. Fora de escopo

## 4. Regras de negócio

## 5. Modelo de dados sugerido

## 6. Endpoints backend

## 7. Telas frontend

## 8. Permissões

## 9. Auditoria

## 10. Testes

## 11. Critérios de aceite
```

## Estrutura das tasks

```md
# Tasks XX — Nome do módulo

## Task 01 — Nome

### Objetivo
...

### Contexto
...

### Arquivos prováveis
...

### Passos
...

### Critérios de aceite
...

### Testes esperados
...

### Fora de escopo
...
```

## Regras

- Sempre separar V1 de V2.
- Sempre considerar autorização no backend.
- Sempre considerar auditoria para ações sensíveis.
- Sempre considerar UUID, `company_id`, `branch_id` e timestamps em entidades principais.
- Não incluir TEF, Pix automático ou emissão fiscal real na V1 inicial.
