"""HTTP routes for backup."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/backup", tags=["backup"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "backup", "status": "ok"}
