"""Explicit module router registry."""

from fastapi import FastAPI

from app.modules.auth.router import router as auth_router
from app.modules.backup.router import router as backup_router
from app.modules.cash_register.router import router as cash_register_router
from app.modules.containers.router import router as containers_router
from app.modules.customers.router import router as customers_router
from app.modules.delivery.router import router as delivery_router
from app.modules.fiscal.router import router as fiscal_router
from app.modules.inventory.router import router as inventory_router
from app.modules.payments.router import router as payments_router
from app.modules.printing.router import router as printing_router
from app.modules.products.router import router as products_router
from app.modules.reports.router import router as reports_router
from app.modules.roles.router import router as roles_router
from app.modules.sales.router import router as sales_router
from app.modules.sync.router import router as sync_router
from app.modules.users.router import router as users_router

MODULE_ROUTERS = [
    auth_router,
    users_router,
    roles_router,
    products_router,
    inventory_router,
    cash_register_router,
    sales_router,
    payments_router,
    printing_router,
    delivery_router,
    customers_router,
    containers_router,
    fiscal_router,
    backup_router,
    sync_router,
    reports_router,
]


def register_module_routers(app: FastAPI) -> None:
    """Register Spec 03 module routers on the FastAPI app."""
    for router in MODULE_ROUTERS:
        app.include_router(router)
