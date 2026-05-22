"""Backend authentication and token protection helpers."""

from base64 import urlsafe_b64encode
from hashlib import sha256

from cryptography.fernet import Fernet

from app.core.config import settings


class TokenCipher:
    """Encrypt and decrypt Keycloak tokens before database persistence."""

    def __init__(self, secret: str) -> None:
        key = urlsafe_b64encode(sha256(secret.encode("utf-8")).digest())
        self._fernet = Fernet(key)

    @classmethod
    def from_settings(cls) -> "TokenCipher":
        return cls(settings.auth_token_encryption_key)

    def encrypt(self, token: str) -> str:
        return self._fernet.encrypt(token.encode("utf-8")).decode("utf-8")

    def decrypt(self, encrypted_token: str) -> str:
        return self._fernet.decrypt(encrypted_token.encode("utf-8")).decode("utf-8")
