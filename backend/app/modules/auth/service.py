"""Business rules for backend-owned authentication."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from cryptography.fernet import InvalidToken
from sqlalchemy.orm import Session

from app.core.audit import AuditContext
from app.core.config import settings
from app.core.keycloak import (
    InvalidCredentialsError,
    InvalidKeycloakTokenError,
    KeycloakClient,
    KeycloakTokenSet,
    KeycloakUnavailableError,
)
from app.core.permissions import permissions_for_roles
from app.core.security import TokenCipher
from app.modules.audit.repository import AuditRepository
from app.modules.auth.models import AuthSession
from app.modules.auth.repository import AuthSessionRepository
from app.modules.auth.schemas import LoginRequest
from app.modules.users.models import User
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import AuthenticatedUserResponse


class InvalidLoginError(Exception):
    """Raised when user credentials are invalid."""


class AuthProviderUnavailableError(Exception):
    """Raised when Keycloak cannot process an auth operation."""


class SessionNotFoundError(Exception):
    """Raised when the session cookie is absent or unknown."""


class SessionExpiredError(Exception):
    """Raised when the local session or refresh token is expired."""


class SessionRevokedError(Exception):
    """Raised when the local session was revoked."""


class InvalidSessionError(Exception):
    """Raised when token validation fails for an existing session."""


@dataclass(frozen=True)
class RequestMetadata:
    user_agent: str | None
    ip_address: str | None


class AuthService:
    """Authenticate users and manage backend sessions."""

    def __init__(
        self,
        db: Session,
        keycloak: KeycloakClient,
        token_cipher: TokenCipher,
    ) -> None:
        self.db = db
        self.keycloak = keycloak
        self.token_cipher = token_cipher
        self.sessions = AuthSessionRepository(db)
        self.users = UserRepository(db)
        self.audit = AuditRepository(db)

    def login(
        self,
        payload: LoginRequest,
        metadata: RequestMetadata,
    ) -> tuple[AuthSession, AuthenticatedUserResponse]:
        try:
            tokens = self.keycloak.authenticate(payload.username, payload.password)
            identity = self.keycloak.extract_identity(tokens.access_token)
        except InvalidCredentialsError as exc:
            raise InvalidLoginError from exc
        except (InvalidKeycloakTokenError, KeycloakUnavailableError) as exc:
            raise AuthProviderUnavailableError from exc

        user = self.users.sync_from_keycloak(identity)
        session = self._build_session(user, tokens, metadata)
        self.sessions.create_session(session)
        self.audit.record(
            AuditContext(
                user_id=user.id,
                action="login",
                resource="auth_sessions",
                resource_id=session.id,
                ip_address=metadata.ip_address,
                user_agent=metadata.user_agent,
            ),
        )
        self.db.commit()
        self.db.refresh(session)
        self.db.refresh(user)
        return session, self._user_response(user)

    def get_current_session(self, session_id: str | None) -> AuthSession:
        if not session_id:
            raise SessionNotFoundError

        session = self.sessions.get_session_by_id(session_id)
        if session is None:
            raise SessionNotFoundError
        self._ensure_session_valid(session)
        self.sessions.mark_session_as_used(session)
        self.db.commit()
        self.db.refresh(session)
        return session

    def get_current_user(self, session_id: str | None) -> AuthenticatedUserResponse:
        session = self.get_current_session(session_id)
        session = self._refresh_if_needed(session)
        access_token = self.token_cipher.decrypt(session.access_token_encrypted)

        try:
            self.keycloak.validate_access_token(access_token)
        except InvalidKeycloakTokenError as exc:
            raise InvalidSessionError from exc

        user = self.users.get_by_id(session.user_id)
        if user is None or not user.is_active:
            raise InvalidSessionError
        return self._user_response(user)

    def refresh_session(self, session_id: str | None) -> None:
        session = self.get_current_session(session_id)
        self._refresh_tokens(session)
        self.audit.record(
            AuditContext(
                user_id=session.user_id,
                action="session_refreshed",
                resource="auth_sessions",
                resource_id=session.id,
            ),
        )
        self.db.commit()

    def logout(self, session_id: str | None) -> None:
        if not session_id:
            return

        session = self.sessions.get_session_by_id(session_id)
        if session is None:
            return

        if session.revoked_at is None:
            keycloak_logout_failed = False
            try:
                refresh_token = self.token_cipher.decrypt(
                    session.refresh_token_encrypted,
                )
                self.keycloak.logout(refresh_token)
            except (
                InvalidKeycloakTokenError,
                InvalidToken,
                KeycloakUnavailableError,
                ValueError,
            ):
                keycloak_logout_failed = True
            _ = keycloak_logout_failed
            self.sessions.revoke_session(session)
            self.audit.record(
                AuditContext(
                    user_id=session.user_id,
                    action="logout",
                    resource="auth_sessions",
                    resource_id=session.id,
                ),
            )
            self.db.commit()

    def _build_session(
        self,
        user: User,
        tokens: KeycloakTokenSet,
        metadata: RequestMetadata,
    ) -> AuthSession:
        now = datetime.now(UTC)
        return AuthSession(
            user_id=user.id,
            keycloak_subject=user.keycloak_subject,
            access_token_encrypted=self.token_cipher.encrypt(tokens.access_token),
            refresh_token_encrypted=self.token_cipher.encrypt(tokens.refresh_token),
            id_token_encrypted=self._encrypt_optional(tokens.id_token),
            access_token_expires_at=now + timedelta(seconds=tokens.expires_in),
            refresh_token_expires_at=now + timedelta(seconds=tokens.refresh_expires_in),
            session_expires_at=now
            + timedelta(minutes=settings.auth_session_ttl_minutes),
            user_agent=metadata.user_agent,
            ip_address=metadata.ip_address,
            last_used_at=now,
        )

    def _refresh_if_needed(self, session: AuthSession) -> AuthSession:
        if not self._is_expired(session.access_token_expires_at):
            return session
        self._refresh_tokens(session)
        self.db.commit()
        self.db.refresh(session)
        return session

    def _refresh_tokens(self, session: AuthSession) -> None:
        self._ensure_session_valid(session)
        try:
            refresh_token = self.token_cipher.decrypt(session.refresh_token_encrypted)
            tokens = self.keycloak.refresh(refresh_token)
        except (InvalidCredentialsError, InvalidKeycloakTokenError) as exc:
            self.sessions.revoke_session(session)
            self.db.commit()
            raise SessionExpiredError from exc
        except KeycloakUnavailableError as exc:
            raise AuthProviderUnavailableError from exc

        now = datetime.now(UTC)
        self.sessions.update_session_tokens(
            session=session,
            access_token_encrypted=self.token_cipher.encrypt(tokens.access_token),
            refresh_token_encrypted=self.token_cipher.encrypt(tokens.refresh_token),
            id_token_encrypted=self._encrypt_optional(tokens.id_token),
            access_token_expires_at=now + timedelta(seconds=tokens.expires_in),
            refresh_token_expires_at=now + timedelta(seconds=tokens.refresh_expires_in),
        )

    def _ensure_session_valid(self, session: AuthSession) -> None:
        if session.revoked_at is not None:
            raise SessionRevokedError
        if self._is_expired(session.session_expires_at) or self._is_expired(
            session.refresh_token_expires_at,
        ):
            raise SessionExpiredError

    def _encrypt_optional(self, token: str | None) -> str | None:
        if token is None:
            return None
        return self.token_cipher.encrypt(token)

    def _user_response(self, user: User) -> AuthenticatedUserResponse:
        roles = self._roles_from_user(user)
        return AuthenticatedUserResponse(
            id=user.id,
            keycloak_subject=user.keycloak_subject,
            username=user.username,
            name=user.name,
            email=user.email,
            roles=roles,
            permissions=permissions_for_roles(roles),
        )

    @staticmethod
    def _roles_from_user(user: User) -> list[str]:
        try:
            roles = json.loads(user.roles_json)
        except json.JSONDecodeError:
            return []
        if not isinstance(roles, list):
            return []
        return [str(role) for role in roles]

    @staticmethod
    def _is_expired(value: datetime) -> bool:
        if value.tzinfo is None:
            value = value.replace(tzinfo=UTC)
        return value <= datetime.now(UTC)
