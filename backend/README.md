# Backend

Backend local do PDV Distribuidora de Bebidas.

Esta pasta vai concentrar a API FastAPI, integrações com Keycloak via backend,
autorização, auditoria, persistência com SQLAlchemy/Alembic e módulos de domínio.

Nesta etapa inicial os arquivos são placeholders estruturais. Regras de negócio,
autenticação real, autorização real, migrations e endpoints funcionais serão
implementados nas próximas specs.

## Organização

- `app/main.py`: ponto de entrada da aplicação FastAPI.
- `app/core/`: configuração, banco, segurança, Keycloak, permissões, auditoria e exceções.
- `app/modules/`: módulos de domínio.
- `app/migrations/`: estrutura futura para Alembic.
- `tests/`: testes unitários e de integração.

## Regras arquiteturais

- O backend é a fonte da verdade.
- O frontend deve autenticar sempre via backend, nunca diretamente no Keycloak.
- Autorização sensível fica no backend.
- Ações sensíveis devem prever auditoria.
- Impressão e fiscal são pontos plugáveis.
