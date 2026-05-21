"""HTTP routes for delivery."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/delivery", tags=["delivery"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "delivery", "status": "ok"}
