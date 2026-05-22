"""Runtime configuration for the FastAPI backend."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings loaded exclusively from process environment variables."""

    app_env: str = "local"
    app_name: str = "PDV Distribuidora"
    app_version: str = "0.1.0"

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
