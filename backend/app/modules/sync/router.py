"""HTTP routes for sync."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/sync", tags=["sync"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "sync", "status": "ok"}
