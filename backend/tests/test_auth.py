"""Tests for backend-owned Keycloak login flow."""

from datetime import UTC, datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import TokenCipher
from app.modules.auth.models import AuthSession
from app.modules.auth.repository import AuthSessionRepository
from tests.conftest import LocalASGIClient


def login(client: LocalASGIClient) -> object:
    return client.post(
        "/v1/auth/login",
        json={"username": "admin", "password": "admin123"},
    )


def test_login_creates_http_only_session_cookie_and_never_returns_tokens(
    client: LocalASGIClient,
    db_session: Session,
) -> None:
    response = login(client)

    assert response.status_code == 200
    body = response.json()
    assert body["user"]["username"] == "admin"
    assert body["user"]["roles"] == ["ADMIN"]
    assert "tasks:read" in body["user"]["permissions"]
    assert "audit:read" in body["user"]["permissions"]
    assert "access_token" not in str(body)
    assert "refresh_token" not in str(body)
    assert "authstack_session_id=" in response.headers["set-cookie"]
    assert "HttpOnly" in response.headers["set-cookie"]

    session = db_session.scalar(select(AuthSession))
    assert session is not None
    assert session.keycloak_subject == "kc-admin-sub"
    assert session.access_token_encrypted != "access:admin"


def test_login_with_invalid_credentials_returns_401(
    client: LocalASGIClient,
    fake_keycloak: object,
) -> None:
    fake_keycloak.invalid_credentials = True

    response = login(client)

    assert response.status_code == 401
    assert response.json() == {"detail": "Usuário ou senha inválidos."}


def test_login_with_unavailable_keycloak_returns_503(
    client: LocalASGIClient,
    fake_keycloak: object,
) -> None:
    fake_keycloak.unavailable = True

    response = login(client)

    assert response.status_code == 503
    assert response.json() == {"detail": "Serviço de autenticação indisponível."}


def test_me_returns_current_user_with_valid_session(client: LocalASGIClient) -> None:
    assert login(client).status_code == 200

    response = client.get("/v1/auth/me")

    assert response.status_code == 200
    assert response.json()["username"] == "admin"


def test_me_without_session_returns_401(client: LocalASGIClient) -> None:
    response = client.get("/v1/auth/me")

    assert response.status_code == 401
    assert response.json() == {"detail": "Sessão não encontrada."}


def test_me_with_revoked_session_returns_401(
    client: LocalASGIClient,
    db_session: Session,
) -> None:
    assert login(client).status_code == 200
    session = db_session.scalar(select(AuthSession))
    assert session is not None
    AuthSessionRepository(db_session).revoke_session(session)
    db_session.commit()

    response = client.get("/v1/auth/me")

    assert response.status_code == 401
    assert response.json() == {"detail": "Sessão revogada."}


def test_me_with_expired_session_returns_401(
    client: LocalASGIClient,
    db_session: Session,
) -> None:
    assert login(client).status_code == 200
    session = db_session.scalar(select(AuthSession))
    assert session is not None
    session.session_expires_at = datetime.now(UTC) - timedelta(minutes=1)
    db_session.commit()

    response = client.get("/v1/auth/me")

    assert response.status_code == 401
    assert response.json() == {"detail": "Sessão expirada."}


def test_refresh_replaces_encrypted_tokens(
    client: LocalASGIClient,
    db_session: Session,
) -> None:
    assert login(client).status_code == 200
    session = db_session.scalar(select(AuthSession))
    assert session is not None
    old_access = session.access_token_encrypted

    response = client.post("/v1/auth/refresh")

    assert response.status_code == 200
    assert response.json() == {"message": "Sessão renovada com sucesso."}
    db_session.refresh(session)
    assert session.access_token_encrypted != old_access


def test_refresh_with_invalid_refresh_revokes_session(
    client: LocalASGIClient,
    db_session: Session,
    fake_keycloak: object,
) -> None:
    assert login(client).status_code == 200
    fake_keycloak.invalid_refresh = True

    response = client.post("/v1/auth/refresh")

    assert response.status_code == 401
    session = db_session.scalar(select(AuthSession))
    assert session is not None
    assert session.revoked_at is not None


def test_logout_revokes_session_and_removes_cookie(
    client: LocalASGIClient,
    db_session: Session,
) -> None:
    assert login(client).status_code == 200

    response = client.post("/v1/auth/logout")

    assert response.status_code == 200
    assert "authstack_session_id=" in response.headers["set-cookie"]
    assert "Max-Age=0" in response.headers["set-cookie"]
    session = db_session.scalar(select(AuthSession))
    assert session is not None
    assert session.revoked_at is not None


def test_protected_check_requires_session(client: LocalASGIClient) -> None:
    response = client.get("/v1/auth/protected-check")

    assert response.status_code == 401


def test_protected_check_returns_user_for_authenticated_session(
    client: LocalASGIClient,
) -> None:
    assert login(client).status_code == 200

    response = client.get("/v1/auth/protected-check")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["user"]["username"] == "admin"


def test_token_cipher_does_not_store_plaintext() -> None:
    cipher = TokenCipher("test-secret")

    encrypted = cipher.encrypt("sensitive-token")

    assert encrypted != "sensitive-token"
    assert cipher.decrypt(encrypted) == "sensitive-token"
