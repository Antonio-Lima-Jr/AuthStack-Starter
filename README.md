# PDV Distribuidora de Bebidas

Sistema PDV local-first para uma distribuidora de bebidas, pensado para uso inicial em uma operação familiar no Distrito Federal e com arquitetura preparada para evolução futura para produto comercial.

## Objetivo do projeto

Construir uma base sólida para uma V1 operacional capaz de atender venda no balcão, retirada, delivery, caixa, estoque, clientes, vasilhame retornável da Coca-Cola, impressão térmica e integração fiscal futura.

## Stack definida

- Frontend: Angular
- Backend local: Python + FastAPI
- Banco local: PostgreSQL
- Autenticação e autorização: Keycloak local
- Proxy reverso: Nginx
- Ambiente local de desenvolvimento: Docker Compose

## Arquitetura local-first

- O sistema roda em um servidor local da loja.
- O frontend é acessado pelo navegador em computadores e celulares na mesma rede local.
- A operação continua funcionando sem internet, desde que a rede local e o servidor estejam disponíveis.
- O backend é a fonte da verdade para regras de negócio, autenticação, autorização, auditoria, impressão e integrações futuras.
- O frontend nunca acessa o Keycloak diretamente; o fluxo definido é `Angular -> FastAPI -> Keycloak`.

## Uso do Nginx

O Nginx será usado como proxy reverso local, concentrando o acesso em uma única entrada HTTP e encaminhando as rotas para frontend, backend e Keycloak.

## Docker Compose

- O arquivo principal do ambiente local fica em `docker/docker-compose.yml`.
- O arquivo real de ambiente deve ficar em `docker/.env`.
- O arquivo `docker/.env` não deve ser versionado.
- O arquivo `docker/.env.example` deve ser versionado.

## Fluxo normal de execução

A estrutura da V1 deve permitir execução local com Docker Compose a partir da pasta `docker/`, com o objetivo de suportar um fluxo como:

```bash
cd docker
docker compose up --build
```

## Fluxo de debug

O backend deve ser preparado para debug no container com VS Code e `debugpy`, usando configuração de attach prevista em `.vscode/` e `.devcontainer/`.

## Ordem recomendada de desenvolvimento

1. Estrutura do repositório
2. Docker Compose local com PostgreSQL e Keycloak
3. Backend FastAPI base
4. Frontend Angular base
5. Login via backend usando Keycloak
6. Usuários, cargos e permissões
7. Produtos
8. Estoque
9. Caixa
10. PDV e vendas
11. Pagamentos manuais
12. Impressão
13. Delivery
14. Clientes
15. Vasilhame Coca-Cola
16. FiscalProvider mockado
17. Backup local
18. Sync queue
19. Relatórios básicos

## Estrutura principal do repositório

- `docs/`: documentação do projeto, specs, tasks e decisões técnicas.
- `backend/`: aplicação FastAPI, módulos de domínio, migrations e testes.
- `frontend/`: aplicação Angular organizada em `core`, `shared` e `modules`.
- `nginx/`: configuração do proxy reverso local.
- `docker/`: Dockerfiles, Compose e arquivos auxiliares do ambiente local.
- `scripts/`: automações de desenvolvimento, banco e backup.
- `storage/`: diretórios locais para backups, impressões e logs.
- `.vscode/`: configuração de debug e produtividade no editor.
- `.devcontainer/`: configuração de desenvolvimento em container.

## Referências

- Visão funcional e arquitetural detalhada: [docs/README.md](docs/README.md)
- Spec desta etapa: [docs/specs/01-repository-structure.md](docs/specs/01-repository-structure.md)
- Task desta etapa: [docs/Tasks/01-repository-structure.md](docs/Tasks/01-repository-structure.md)
