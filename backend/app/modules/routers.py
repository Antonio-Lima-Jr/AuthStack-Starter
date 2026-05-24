"""Explicit module router registry."""

from fastapi import FastAPI

from app.modules.audit.router import router as audit_router
from app.modules.auth.router import router as auth_router
from app.modules.roles.router import router as roles_router
from app.modules.tasks.router import router as tasks_router
from app.modules.users.router import router as users_router

MODULE_ROUTERS = [
    auth_router,
    users_router,
    roles_router,
    audit_router,
    tasks_router,
]


def register_module_routers(app: FastAPI) -> None:
    """Register application module routers on the FastAPI app."""
    for router in MODULE_ROUTERS:
        app.include_router(router)
