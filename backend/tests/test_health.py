"""Tests for base health and metadata endpoints."""

from app.core.config import settings
from app.main import create_app
from tests.conftest import LocalASGIClient


def test_root_health_returns_ok() -> None:
    client = LocalASGIClient(create_app())

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_v1_health_returns_ok() -> None:
    client = LocalASGIClient(create_app())

    response = client.get("/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_v1_info_returns_application_metadata() -> None:
    client = LocalASGIClient(create_app())

    response = client.get("/v1/info")

    assert response.status_code == 200
    assert response.json()["app_name"]
    assert response.json()["app_env"]
    assert response.json()["app_version"] == settings.app_version


def test_v1_docs_and_openapi_are_configured() -> None:
    client = LocalASGIClient(create_app())

    docs_response = client.get("/v1/docs")
    openapi_response = client.get("/v1/openapi.json")

    assert docs_response.status_code == 200
    assert "openapi.json" in docs_response.text
    assert openapi_response.status_code == 200
    openapi_schema = openapi_response.json()
    assert openapi_schema["info"]["version"] == settings.app_version
    assert openapi_schema["servers"] == [{"url": settings.api_public_prefix}]


def test_development_cors_allows_local_frontend_origin() -> None:
    client = LocalASGIClient(create_app())

    response = client.options(
        "/v1/health",
        headers={
            "Origin": "http://localhost:4200",
            "Access-Control-Request-Method": "GET",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:4200"
