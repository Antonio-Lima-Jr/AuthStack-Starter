"""HTTP routes for reports."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/reports", tags=["reports"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "reports", "status": "ok"}
