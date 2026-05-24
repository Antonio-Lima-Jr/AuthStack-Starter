"""Runtime configuration for the FastAPI backend."""

from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings loaded exclusively from process environment variables."""

    app_env: str = "local"
    app_name: str = "AuthStack Starter"
    app_version: str = "0.1.0"

    backend_host: str = "backend"
    backend_port: int = 18080
    api_public_prefix: str = "/api"

    postgres_host: str = "postgres"
    postgres_port: int = 5432
    postgres_db: str = "authstack"
    postgres_user: str = "authstack_user"
    postgres_password: str = "authstack_password"

    keycloak_host: str = "keycloak"
    keycloak_port: int = 8080
    keycloak_realm: str = "authstack"
    keycloak_client_id: str = "authstack-backend"
    keycloak_client_secret: str = "change-me"
    keycloak_base_url: str = "http://keycloak:8080/auth"

    auth_session_cookie_name: str = "authstack_session_id"
    auth_session_cookie_secure: bool = False
    auth_session_cookie_samesite: Literal["lax", "strict", "none"] = "lax"
    auth_session_ttl_minutes: int = 480
    auth_token_encryption_key: str = "change-me"

    log_dir: str = "/app/storage/logs"

    model_config = SettingsConfigDict(env_file=None, extra="ignore")

    @property
    def database_url(self) -> str:
        """SQLAlchemy URL for the local PostgreSQL database."""
        return (
            f"postgresql+psycopg://{self.postgres_user}:"
            f"{self.postgres_password}@{self.postgres_host}:"
            f"{self.postgres_port}/{self.postgres_db}"
        )


settings = Settings()
