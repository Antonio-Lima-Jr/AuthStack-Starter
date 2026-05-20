"""Application configuration placeholder."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    app_name: str = "PDV Distribuidora API"
    environment: str = "local"

    model_config = SettingsConfigDict(env_prefix="PDV_", env_file=None)


settings = Settings()
