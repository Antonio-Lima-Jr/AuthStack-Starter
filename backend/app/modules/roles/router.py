"""HTTP routes for roles."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/roles", tags=["roles"])


@router.get("/health")
async def health() -> dict[str, str]:
    return {"module": "roles", "status": "ok"}
