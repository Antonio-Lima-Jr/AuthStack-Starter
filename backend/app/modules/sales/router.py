"""HTTP routes for sales."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/sales", tags=["sales"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "sales", "status": "ok"}
