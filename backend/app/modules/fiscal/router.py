"""HTTP routes for fiscal operations."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/fiscal", tags=["fiscal"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "fiscal", "status": "ok"}
