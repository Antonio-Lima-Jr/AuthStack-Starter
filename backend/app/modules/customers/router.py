"""HTTP routes for customers."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/customers", tags=["customers"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"module": "customers", "status": "ok"}
