# Spec 03 — Backend FastAPI Base

# Contexto geral do projeto

Projeto: **PDV Distribuidora de Bebidas**

Este projeto será um sistema PDV local-first para uma distribuidora de bebidas.

Stack definida:

- **Proxy reverso:** Nginx
- **Frontend:** Angular
- **Backend local:** Python + FastAPI
- **Banco local:** PostgreSQL
- **Autenticação/autorização:** Keycloak local
- **Execução local:** Docker Compose
- **Modo de acesso:** navegador na rede local
- **Fluxo de autenticação:** Angular -> FastAPI -> Keycloak

Premissas importantes:

- O sistema deve funcionar sem internet, desde que o servidor local e a rede local estejam funcionando.
- O frontend nunca deve se comunicar diretamente com o Keycloak.
- O backend é a fonte da verdade para regras de negócio e autorização.
- Toda ação sensível deve ser validada no backend.
- Nginx será usado como proxy reverso local.
- O acesso final desejado será algo como `http://servidor-local`.
- Em desenvolvimento, o Docker Compose ficará dentro da pasta `docker/`.
- O arquivo `.env` real ficará dentro da pasta `docker/`.
- O arquivo `docker/.env` não deve ser versionado.
- O arquivo `docker/.env.example` deve ser versionado.
- Cada serviço no Compose deve declarar explicitamente suas variáveis em `environment`.
- O projeto deve permitir execução normal com `docker compose up --build`.
- O projeto deve permitir debug do backend no container usando VS Code e `debugpy`.

## 1. Objetivo

Implementar a base inicial do backend FastAPI.

Esta etapa deve criar uma API mínima, organizada, configurável por variáveis de ambiente, com health check, estrutura modular, documentação OpenAPI e suporte para execução normal e debug dentro do container.

Ainda não deve implementar regras de negócio completas, login real, permissões reais ou banco de dados completo.

---

## 2. Escopo

Implementar:

- aplicação FastAPI em `backend/app/main.py`;
- configuração centralizada em `backend/app/core/config.py`;
- health check;
- estrutura inicial de routers;
- padrão de exceções;
- CORS inicial;
- endpoint de informações básicas da aplicação;
- testes mínimos com pytest;
- dependências base no `pyproject.toml`;
- suporte a execução via Docker Compose.

---

## 3. Dependências mínimas

No `backend/pyproject.toml`, incluir:

```toml
[project]
name = "pdv-backend"
version = "0.1.0"
description = "Backend FastAPI local-first para PDV Distribuidora"
requires-python = ">=3.12"
dependencies = [
    "fastapi",
    "uvicorn[standard]",
    "pydantic",
    "pydantic-settings",
    "sqlalchemy",
    "psycopg[binary]",
    "alembic",
    "httpx",
    "python-multipart"
]

[project.optional-dependencies]
dev = [
    "pytest",
    "pytest-asyncio",
    "httpx",
    "ruff",
    "mypy",
    "debugpy"
]

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.ruff]
line-length = 88
target-version = "py312"
```

---

## 4. Configuração

Arquivo:

```text
backend/app/core/config.py
```

Criar classe `Settings` usando `pydantic-settings`.

```python
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "local"
    app_name: str = "PDV Distribuidora"

    backend_host: str = "backend"
    backend_port: int = 18080

    postgres_host: str = "postgres"
    postgres_port: int = 5432
    postgres_db: str = "pdv"
    postgres_user: str = "pdv_user"
    postgres_password: str = "pdv_password"

    keycloak_host: str = "keycloak"
    keycloak_port: int = 8080
    keycloak_realm: str = "pdv-distribuidora"
    keycloak_client_id: str = "pdv-backend"
    keycloak_client_secret: str = "change-me"

    backup_dir: str = "/app/storage/backups"
    log_dir: str = "/app/storage/logs"
    print_dir: str = "/app/storage/prints"

    model_config = SettingsConfigDict(
        env_file=None,
        extra="ignore",
    )

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg://{self.postgres_user}:"
            f"{self.postgres_password}@{self.postgres_host}:"
            f"{self.postgres_port}/{self.postgres_db}"
        )


settings = Settings()
```

---

## 5. Aplicação principal

Arquivo:

```text
backend/app/main.py
```

Implementar:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_swagger_ui_html
from starlette.responses import HTMLResponse

from app.core.config import settings


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        docs_url=None,
        openapi_url="/v1/openapi.json",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/health", tags=["health"])
    def root_health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/v1/docs", include_in_schema=False)
    def swagger_docs() -> HTMLResponse:
        return get_swagger_ui_html(
            openapi_url="openapi.json",
            title=f"{settings.app_name} - Swagger UI",
        )

    @app.get("/v1/health", tags=["health"])
    def v1_health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/v1/info", tags=["info"])
    def v1_info() -> dict[str, str]:
        return {
            "app_name": settings.app_name,
            "app_env": settings.app_env,
        }

    return app


app = create_app()
```

---

## 6. Estrutura core

Criar arquivos base:

```text
backend/app/core/
  config.py
  database.py
  security.py
  keycloak.py
  permissions.py
  audit.py
  exceptions.py
```

Nesta etapa:

- `database.py` pode conter apenas função ou placeholder de engine/session;
- `security.py` pode conter placeholders de autenticação;
- `keycloak.py` pode conter placeholder do cliente Keycloak;
- `permissions.py` pode conter placeholders de autorização;
- `audit.py` pode conter placeholder de auditoria;
- `exceptions.py` deve conter exceções base do projeto.

---

## 7. Routers dos módulos

Cada módulo deve ter pelo menos um router placeholder quando fizer sentido.

Exemplo:

```python
from fastapi import APIRouter

router = APIRouter(prefix="/api/products", tags=["products"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "products", "status": "ok"}
```

Módulos previstos:

```text
auth
users
roles
products
inventory
cash_register
sales
payments
printing
delivery
customers
containers
fiscal
backup
sync
reports
```

---

## 8. Testes

Criar:

```text
backend/tests/test_health.py
```

Testes mínimos:

```python
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_api_health() -> None:
    response = client.get("/v1/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_api_info() -> None:
    response = client.get("/v1/info")

    assert response.status_code == 200
    assert "app_name" in response.json()
```

---

## 9. Comandos esperados

Rodar local dentro do container:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 18080 --reload
```

Rodar testes:

```bash
cd backend
pytest
```

Rodar pelo Docker:

```bash
cd docker
docker compose up --build backend
```

Rodar debug:

```bash
cd docker
docker compose -f docker-compose.yml -f docker-compose.debug.yml up --build
```

---

## 10. Conceito de pronto

Esta spec estará pronta quando:

- backend FastAPI iniciar no container;
- `/health` responder;
- `/v1/health` responder;
- `/v1/info` responder;
- `/v1/docs` abrir a documentação Swagger;
- configurações forem lidas por variáveis de ambiente;
- `pyproject.toml` existir e instalar dependências;
- testes mínimos passarem;
- backend puder rodar em modo normal;
- backend puder rodar em modo debug com `debugpy`;
- VS Code puder anexar ao backend em execução;
- código estiver organizado em `app/core` e `app/modules`;
- nenhuma regra de negócio complexa tiver sido implementada ainda.
