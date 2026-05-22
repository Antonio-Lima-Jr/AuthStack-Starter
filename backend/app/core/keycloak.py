"""Backend-owned Keycloak integration."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import httpx
import jwt
from jwt import PyJWKClient

from app.core.config import settings


class InvalidCredentialsError(Exception):
    """Raised when Keycloak rejects user credentials."""


class KeycloakUnavailableError(Exception):
    """Raised when Keycloak cannot complete an auth operation."""


class InvalidKeycloakTokenError(Exception):
    """Raised when a Keycloak token cannot be validated."""


@dataclass(frozen=True)
class KeycloakTokenSet:
    access_token: str
    refresh_token: str
    id_token: str | None
    expires_in: int
    refresh_expires_in: int


@dataclass(frozen=True)
class KeycloakIdentity:
    subject: str
    username: str
    name: str | None
    email: str | None
    roles: list[str]


class KeycloakClient:
    """Small client for the local Keycloak OIDC endpoints."""

    def __init__(
        self,
        base_url: str = settings.keycloak_base_url,
        realm: str = settings.keycloak_realm,
        client_id: str = settings.keycloak_client_id,
        client_secret: str = settings.keycloak_client_secret,
        timeout_seconds: float = 5.0,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.realm = realm
        self.client_id = client_id
        self.client_secret = client_secret
        self.timeout_seconds = timeout_seconds

    @property
    def issuer(self) -> str:
        return f"{self.base_url}/realms/{self.realm}"

    @property
    def token_url(self) -> str:
        return f"{self.issuer}/protocol/openid-connect/token"

    @property
    def logout_url(self) -> str:
        return f"{self.issuer}/protocol/openid-connect/logout"

    @property
    def jwks_url(self) -> str:
        return f"{self.issuer}/protocol/openid-connect/certs"

    def authenticate(self, username: str, password: str) -> KeycloakTokenSet:
        payload = {
            "grant_type": "password",
            "client_id": self.client_id,
            "client_secret": self.client_secret,
            "username": username,
            "password": password,
            "scope": "openid",
        }
        return self._request_token(payload)

    def refresh(self, refresh_token: str) -> KeycloakTokenSet:
        payload = {
            "grant_type": "refresh_token",
            "client_id": self.client_id,
            "client_secret": self.client_secret,
            "refresh_token": refresh_token,
        }
        return self._request_token(payload)

    def logout(self, refresh_token: str) -> None:
        payload = {
            "client_id": self.client_id,
            "client_secret": self.client_secret,
            "refresh_token": refresh_token,
        }
        try:
            response = httpx.post(
                self.logout_url,
                data=payload,
                timeout=self.timeout_seconds,
            )
        except httpx.HTTPError as exc:
            raise KeycloakUnavailableError from exc

        if response.status_code >= 500:
            raise KeycloakUnavailableError

    def validate_access_token(self, access_token: str) -> dict[str, Any]:
        try:
            signing_key = PyJWKClient(self.jwks_url).get_signing_key_from_jwt(
                access_token,
            )
            payload = jwt.decode(
                access_token,
                signing_key.key,
                algorithms=["RS256"],
                issuer=self.issuer,
                options={"verify_aud": False},
            )
        except Exception as exc:
            raise InvalidKeycloakTokenError from exc

        if not isinstance(payload, dict):
            raise InvalidKeycloakTokenError
        return payload

    def extract_identity(self, access_token: str) -> KeycloakIdentity:
        payload = jwt.decode(access_token, options={"verify_signature": False})
        if not isinstance(payload, dict):
            raise InvalidKeycloakTokenError

        subject = str(payload.get("sub") or "")
        username = str(payload.get("preferred_username") or "")
        if not subject or not username:
            raise InvalidKeycloakTokenError

        return KeycloakIdentity(
            subject=subject,
            username=username,
            name=self._optional_string(payload.get("name")),
            email=self._optional_string(payload.get("email")),
            roles=self._extract_roles(payload),
        )

    def _request_token(self, payload: dict[str, str]) -> KeycloakTokenSet:
        try:
            response = httpx.post(
                self.token_url,
                data=payload,
                timeout=self.timeout_seconds,
            )
        except httpx.HTTPError as exc:
            raise KeycloakUnavailableError from exc

        if response.status_code in {400, 401}:
            raise InvalidCredentialsError
        if response.status_code >= 500:
            raise KeycloakUnavailableError

        try:
            response.raise_for_status()
            data = response.json()
            return KeycloakTokenSet(
                access_token=str(data["access_token"]),
                refresh_token=str(data["refresh_token"]),
                id_token=self._optional_string(data.get("id_token")),
                expires_in=int(data.get("expires_in", 300)),
                refresh_expires_in=int(data.get("refresh_expires_in", 1800)),
            )
        except (KeyError, TypeError, ValueError, httpx.HTTPStatusError) as exc:
            raise KeycloakUnavailableError from exc

    def _extract_roles(self, payload: dict[str, Any]) -> list[str]:
        roles: set[str] = set()

        realm_access = payload.get("realm_access")
        if isinstance(realm_access, dict):
            realm_roles = realm_access.get("roles")
            if isinstance(realm_roles, list):
                roles.update(str(role) for role in realm_roles)

        resource_access = payload.get("resource_access")
        if isinstance(resource_access, dict):
            client_access = resource_access.get(self.client_id)
            if isinstance(client_access, dict):
                client_roles = client_access.get("roles")
                if isinstance(client_roles, list):
                    roles.update(str(role) for role in client_roles)

        return sorted(roles)

    @staticmethod
    def _optional_string(value: object) -> str | None:
        if value is None:
            return None
        return str(value)
