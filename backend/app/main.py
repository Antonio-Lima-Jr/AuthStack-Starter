"""FastAPI application entrypoint."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_swagger_ui_html
from starlette.responses import HTMLResponse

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
    openapi_servers = []
    if settings.api_public_prefix:
        openapi_servers.append({"url": settings.api_public_prefix})

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        docs_url=None,
        openapi_url="/v1/openapi.json",
        servers=openapi_servers,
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

    @app.get("/health", tags=["health"])
    async def root_health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/v1/docs", include_in_schema=False)
    async def swagger_docs() -> HTMLResponse:
        return get_swagger_ui_html(
            openapi_url="openapi.json",
            title=f"{settings.app_name} - Swagger UI",
        )

    @app.get("/v1/health", tags=["health"])
    async def v1_health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/v1/info", tags=["info"])
    async def v1_info() -> dict[str, str]:
        return {
            "app_name": settings.app_name,
            "app_env": settings.app_env,
            "app_version": settings.app_version,
        }

    register_module_routers(app)

    return app


app = create_app()
