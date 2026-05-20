# Permissões

A autorização sensível pertence ao backend.

## Regras

- O frontend pode esconder botões ou menus por permissão para melhorar a UX.
- O frontend não pode ser a fonte da verdade de autorização.
- Toda ação sensível deve ser validada pelo backend.
- Ações sensíveis devem gerar auditoria quando forem implementadas.

## Exemplos de Ações Sensíveis

- Abrir ou fechar caixa.
- Cancelar venda.
- Alterar estoque.
- Alterar usuários, cargos e permissões.
- Executar backup ou restore.
