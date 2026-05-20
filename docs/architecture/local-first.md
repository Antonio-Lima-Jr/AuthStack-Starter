# Arquitetura Local-First

O sistema deve continuar operando sem internet, desde que o servidor local e a
rede local estejam disponíveis.

## Premissas

- O banco principal da operação V1 é local.
- O backend local é a fonte da verdade.
- A interface é acessada por dispositivos na mesma rede.
- Integrações externas não podem bloquear venda, caixa ou estoque na V1.

## Evolução

A modelagem deve preparar sincronização futura com `company_id`, `branch_id`,
UUIDs e timestamps, sem transformar a V1 em uma solução SaaS completa.
