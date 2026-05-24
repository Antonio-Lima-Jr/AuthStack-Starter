"""Shared pytest fixtures."""

from collections.abc import Generator
from typing import Any

import httpx
import pytest
from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.database import Base, get_db
from app.core.keycloak import KeycloakClient, KeycloakIdentity, KeycloakTokenSet
from app.core.security import TokenCipher
from app.main import create_app
from app.modules.auth.router import get_keycloak_client, get_token_cipher


class LocalASGIClient:
    """Small synchronous test client backed by httpx ASGITransport."""

    def __init__(self, app: FastAPI) -> None:
        self.app = app
        self.cookies = httpx.Cookies()

    def get(self, url: str, **kwargs: Any) -> httpx.Response:
        return self.request("GET", url, **kwargs)

    def post(self, url: str, **kwargs: Any) -> httpx.Response:
        return self.request("POST", url, **kwargs)

    def patch(self, url: str, **kwargs: Any) -> httpx.Response:
        return self.request("PATCH", url, **kwargs)

    def delete(self, url: str, **kwargs: Any) -> httpx.Response:
        return self.request("DELETE", url, **kwargs)

    def options(self, url: str, **kwargs: Any) -> httpx.Response:
        return self.request("OPTIONS", url, **kwargs)

    def request(self, method: str, url: str, **kwargs: Any) -> httpx.Response:
        import asyncio

        async def send() -> httpx.Response:
            transport = httpx.ASGITransport(app=self.app)
            async with httpx.AsyncClient(
                transport=transport,
                base_url="http://testserver",
                cookies=self.cookies,
            ) as client:
                response = await client.request(method, url, **kwargs)
                self.cookies.update(client.cookies)
                return response

        return asyncio.run(send())


class FakeKeycloakClient(KeycloakClient):
    """Deterministic Keycloak test double."""

    unavailable = False
    invalid_credentials = False
    invalid_refresh = False
    logout_calls = 0

    def authenticate(self, username: str, password: str) -> KeycloakTokenSet:
        if self.unavailable:
            from app.core.keycloak import KeycloakUnavailableError

            raise KeycloakUnavailableError
        if self.invalid_credentials:
            from app.core.keycloak import InvalidCredentialsError

            raise InvalidCredentialsError
        return KeycloakTokenSet(
            access_token=f"access:{username}",
            refresh_token=f"refresh:{username}",
            id_token=f"id:{username}",
            expires_in=300,
            refresh_expires_in=1800,
        )

    def refresh(self, refresh_token: str) -> KeycloakTokenSet:
        if self.invalid_refresh:
            from app.core.keycloak import InvalidCredentialsError

            raise InvalidCredentialsError
        return KeycloakTokenSet(
            access_token="access:refreshed",
            refresh_token="refresh:refreshed",
            id_token="id:refreshed",
            expires_in=300,
            refresh_expires_in=1800,
        )

    def logout(self, refresh_token: str) -> None:
        self.logout_calls += 1

    def validate_access_token(self, access_token: str) -> dict[str, object]:
        return {"sub": "kc-admin-sub"}

    def extract_identity(self, access_token: str) -> KeycloakIdentity:
        username = access_token.split(":", maxsplit=1)[1]
        return KeycloakIdentity(
            subject="kc-admin-sub",
            username=username,
            name="Administrador Local",
            email="admin@authstack.local",
            roles=["ADMIN"],
        )


@pytest.fixture()
def db_session() -> Generator[Session]:
    engine = create_engine(
        "sqlite+pysqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def fake_keycloak() -> FakeKeycloakClient:
    return FakeKeycloakClient()


@pytest.fixture()
def client(
    db_session: Session,
    fake_keycloak: FakeKeycloakClient,
) -> Generator[LocalASGIClient]:
    app = create_app()

    async def override_get_db() -> Generator[Session]:
        yield db_session

    async def override_get_keycloak_client() -> FakeKeycloakClient:
        return fake_keycloak

    async def override_get_token_cipher() -> TokenCipher:
        return TokenCipher("test-secret")

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_keycloak_client] = override_get_keycloak_client
    app.dependency_overrides[get_token_cipher] = override_get_token_cipher

    yield LocalASGIClient(app)
