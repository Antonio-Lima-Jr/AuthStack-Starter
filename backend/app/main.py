"""FastAPI application entrypoint."""

from fastapi import FastAPI

from app.core.config import settings


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
    )

    @app.get("/health", tags=["health"])
    def api_health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/info", tags=["info"])
    def api_info() -> dict[str, str]:
        return {
            "app_name": settings.app_name,
            "app_env": settings.app_env,
            "app_version": settings.app_version,
        }

    return app


app = create_app()
