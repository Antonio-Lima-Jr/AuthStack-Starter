"""HTTP routes for containers."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/containers", tags=["containers"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "containers", "status": "ok"}
