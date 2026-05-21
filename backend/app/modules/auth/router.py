"""HTTP routes for auth."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/auth", tags=["auth"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "auth", "status": "ok"}
