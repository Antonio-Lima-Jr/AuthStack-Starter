"""Tests for module router placeholders."""

from collections.abc import Iterator
from importlib import import_module

import pytest
from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient

from app.main import create_app

MODULE_ROUTERS = [
    ("auth", "/v1/auth/health"),
    ("users", "/v1/users/health"),
    ("roles", "/v1/roles/health"),
    ("products", "/v1/products/health"),
    ("inventory", "/v1/inventory/health"),
    ("cash_register", "/v1/cash_register/health"),
    ("sales", "/v1/sales/health"),
    ("payments", "/v1/payments/health"),
    ("printing", "/v1/printing/health"),
    ("delivery", "/v1/delivery/health"),
    ("customers", "/v1/customers/health"),
    ("containers", "/v1/containers/health"),
    ("fiscal", "/v1/fiscal/health"),
    ("backup", "/v1/backup/health"),
    ("sync", "/v1/sync/health"),
    ("reports", "/v1/reports/health"),
]


def iter_module_routers() -> Iterator[tuple[str, str, APIRouter]]:
    for module_name, health_path in MODULE_ROUTERS:
        router_module = import_module(f"app.modules.{module_name}.router")
        yield module_name, health_path, router_module.router


@pytest.mark.parametrize(
    ("module_name", "health_path", "router"),
    list(iter_module_routers()),
)
def test_module_router_health_placeholder(
    module_name: str,
    health_path: str,
    router: APIRouter,
) -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    response = client.get(health_path)

    assert response.status_code == 200
    assert response.json() == {"module": module_name, "status": "ok"}


@pytest.mark.parametrize(("module_name", "health_path"), MODULE_ROUTERS)
def test_module_router_is_registered_on_application(
    module_name: str,
    health_path: str,
) -> None:
    client = TestClient(create_app())

    response = client.get(health_path)

    assert response.status_code == 200
    assert response.json() == {"module": module_name, "status": "ok"}


def test_module_routes_are_exposed_in_openapi_schema() -> None:
    client = TestClient(create_app())

    response = client.get("/api/openapi.json")
    paths = response.json()["paths"]

    assert response.status_code == 200
    for _, health_path in MODULE_ROUTERS:
        assert health_path in paths
