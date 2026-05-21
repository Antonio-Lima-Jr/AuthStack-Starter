"""HTTP routes for users."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/users", tags=["users"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "users", "status": "ok"}
