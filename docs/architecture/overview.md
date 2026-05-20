# Visão Geral da Arquitetura

O PDV Distribuidora de Bebidas é um sistema local-first para operação de loja,
com backend FastAPI como fonte da verdade, frontend Angular acessado via
navegador e infraestrutura local orquestrada por Docker Compose.

## Componentes

- Angular: interface web responsiva para caixa, estoque, clientes e gestão.
- FastAPI: APIs, regras de negócio, autenticação via Keycloak, autorização e auditoria.
- PostgreSQL: banco local da loja.
- Keycloak: provedor local de identidade, acessado pelo backend.
- Nginx: proxy reverso local para frontend, backend e Keycloak.

## Fluxo Principal

```text
Navegador -> Nginx -> Angular
Angular -> Nginx -> FastAPI -> Keycloak/PostgreSQL
```

O frontend não acessa Keycloak diretamente. Toda autorização real ocorre no
backend.
