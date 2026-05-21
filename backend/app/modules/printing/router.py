"""HTTP routes for printing."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/printing", tags=["printing"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "printing", "status": "ok"}
