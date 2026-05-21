"""HTTP routes for payments."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/payments", tags=["payments"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "payments", "status": "ok"}
