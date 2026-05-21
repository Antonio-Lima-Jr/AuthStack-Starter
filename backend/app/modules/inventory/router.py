"""HTTP routes for inventory."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/inventory", tags=["inventory"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "inventory", "status": "ok"}
