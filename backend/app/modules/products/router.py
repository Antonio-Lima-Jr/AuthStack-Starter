"""HTTP routes for products."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/products", tags=["products"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "products", "status": "ok"}
