"""Tests for base health and metadata endpoints."""

from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import create_app


def test_root_health_returns_ok() -> None:
    client = TestClient(create_app())

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_api_health_returns_ok() -> None:
    client = TestClient(create_app())

    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_api_info_returns_application_metadata() -> None:
    client = TestClient(create_app())

    response = client.get("/api/info")

    assert response.status_code == 200
    assert response.json()["app_name"]
    assert response.json()["app_env"]
    assert response.json()["app_version"] == settings.app_version


def test_api_docs_and_openapi_are_configured() -> None:
    client = TestClient(create_app())

    docs_response = client.get("/api/docs")
    openapi_response = client.get("/api/openapi.json")

    assert docs_response.status_code == 200
    assert openapi_response.status_code == 200
    assert openapi_response.json()["info"]["version"] == settings.app_version
