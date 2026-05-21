"""HTTP routes for cash register."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/cash_register", tags=["cash_register"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "cash_register", "status": "ok"}
