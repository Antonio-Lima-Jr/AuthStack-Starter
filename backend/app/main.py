"""FastAPI application entrypoint."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.modules.routers import register_module_routers

DEV_CORS_ORIGINS = [
    "http://localhost",
    "http://localhost:4200",
    "http://localhost:18080",
    "http://127.0.0.1",
    "http://127.0.0.1:4200",
    "http://127.0.0.1:18080",
]


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
    )

    # Initial development-only CORS. Tighten before production; authorization
    # must always remain in backend dependencies/services, never in CORS.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=DEV_CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    register_module_routers(app)

    @app.get("/health", tags=["health"])
    def root_health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/api/health", tags=["health"])
    def api_health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/api/info", tags=["info"])
    def api_info() -> dict[str, str]:
        return {
            "app_name": settings.app_name,
            "app_env": settings.app_env,
            "app_version": settings.app_version,
        }

    return app


app = create_app()
