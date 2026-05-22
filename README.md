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

## Guia Docker Compose

Antes de subir o ambiente pela primeira vez, crie o arquivo local de ambiente a partir do exemplo:

```bash
cp docker/.env.example docker/.env
```

### Build padrão

O build padrão usa o backend com `gunicorn` e `uvicorn-worker`, PostgreSQL, Keycloak, frontend e Nginx:

```bash
cd docker
docker compose -f docker-compose.yml up --build
```

Para rodar em background:

```bash
cd docker
docker compose -f docker-compose.yml up -d --build
```

O mesmo fluxo pode ser executado pelo script:

```bash
./scripts/dev/start.sh
```

### Build de produção do backend

Para buildar apenas a imagem de produção do backend, use o target `production` do Dockerfile:

```bash
docker build -f docker/backend/Dockerfile --target production -t pdv-backend:production .
```

Para buildar pelo Compose usando o serviço padrão:

```bash
cd docker
docker compose -f docker-compose.yml build backend
```

O container padrão do backend sobe com:

```bash
gunicorn app.main:app -k uvicorn_worker.UvicornWorker --workers "${BACKEND_WORKERS:-4}" --bind "0.0.0.0:${BACKEND_PORT:-18080}" --access-logfile - --error-logfile -
```

### Build de desenvolvimento e debug

Para debug com `debugpy`, `uvicorn --reload` e volume local do backend, use o override de debug:

```bash
cd docker
docker compose -f docker-compose.yml -f docker-compose.debug.yml up --build
```

Ou use o script:

```bash
./scripts/dev/start-debug.sh
```

Depois, no VS Code, use a configuração `Python: Attach FastAPI backend in Docker`.

### Logs, status e parada

Para acompanhar logs:

```bash
cd docker
docker compose -f docker-compose.yml logs -f
```

Ou:

```bash
./scripts/dev/logs.sh
```

Para validar a configuração final do Compose:

```bash
docker compose -f docker/docker-compose.yml config
docker compose -f docker/docker-compose.yml -f docker/docker-compose.debug.yml config
```

Para parar o ambiente:

```bash
cd docker
docker compose -f docker-compose.yml down
```

Ou:

```bash
./scripts/dev/stop.sh
```

URLs principais com `NGINX_PORT=80`:

- Aplicação: `http://localhost/`
- Backend Swagger UI: `http://localhost/api/v1/docs`
- Backend OpenAPI JSON: `http://localhost/api/v1/openapi.json`
- Backend healthcheck: `http://localhost/api/v1/health`
- Keycloak: `http://localhost/auth/`

### Login local

O fluxo de autenticação é `Angular -> FastAPI -> Keycloak`. O Angular chama apenas o backend em `/api/v1/auth/*` e recebe somente o cookie HTTP-only `pdv_session_id`; tokens do Keycloak ficam no backend.

Credencial inicial de desenvolvimento:

```text
usuario: admin
senha: admin123
```

Se o volume do PostgreSQL/Keycloak já tiver sido criado antes do import do realm, recrie o ambiente local para importar `docker/keycloak/realm/pdv-distribuidora-realm.json`.

## Execução local do backend com venv

Para desenvolvimento direto do backend fora do container, crie uma `.venv` local dentro de `backend/`, instale o pacote em modo editável com as dependências de desenvolvimento e execute o FastAPI com `uvicorn`:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --host 127.0.0.1 --port 18080 --reload
```

Em novos terminais, basta reativar o ambiente antes de rodar comandos do backend:

```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --host 127.0.0.1 --port 18080 --reload
```

No Windows puro, prefira o comando com `uvicorn` para desenvolvimento. Para testar `gunicorn`, use Linux, macOS, WSL ou Docker.

Com a `.venv` ativa, os comandos de validação do backend podem ser executados localmente:

```bash
pytest
ruff check .
ruff format --check .
mypy app
alembic current
```

Para conferir se o caminho da aplicação está correto antes de subir o servidor:

```bash
python -c "from app.main import app; print(app)"
```

## Execução robusta do backend

Para simular localmente uma execução mais próxima de produção em Linux, macOS ou WSL, use `gunicorn` com o worker ASGI do pacote `uvicorn-worker`:

```bash
cd backend
source .venv/bin/activate
gunicorn app.main:app -k uvicorn_worker.UvicornWorker --workers 4 --bind 127.0.0.1:18080 --log-level debug --access-logfile -
```

Para expor a API na rede local, como em um cenário de implantação local-first:

```bash
gunicorn app.main:app -k uvicorn_worker.UvicornWorker --workers 4 --bind 0.0.0.0:18080 --access-logfile - --error-logfile -
```

Com a aplicação ativa, acesse:

- Healthcheck: `http://localhost:18080/v1/health`
- Documentação FastAPI: `http://localhost:18080/v1/docs`
- OpenAPI JSON: `http://localhost:18080/v1/openapi.json`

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
