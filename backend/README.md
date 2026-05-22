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

## Execução local para desenvolvimento

Crie uma `.venv` dentro de `backend/`, instale o pacote em modo editável com as dependências de desenvolvimento e rode a API com reload:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --host 127.0.0.1 --port 18080 --reload
```

No Windows puro, use `uvicorn` para desenvolvimento. Para testar `gunicorn`, use Linux, macOS, WSL ou Docker.

Antes de subir o servidor, o import da aplicação pode ser validado com:

```bash
python -c "from app.main import app; print(app)"
```

## Execução robusta para produção

O comando robusto usa `gunicorn` como gerenciador de processos e `uvicorn-worker` como worker ASGI:

```bash
gunicorn app.main:app -k uvicorn_worker.UvicornWorker --workers 4 --bind 0.0.0.0:18080 --access-logfile - --error-logfile -
```

Para teste local sem expor na rede:

```bash
gunicorn app.main:app -k uvicorn_worker.UvicornWorker --workers 4 --bind 127.0.0.1:18080 --log-level debug --access-logfile -
```

Endpoints úteis:

- `http://localhost:18080/api/health`
- `http://localhost:18080/api/docs`
- `http://localhost:18080/api/openapi.json`
