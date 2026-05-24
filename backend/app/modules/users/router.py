"""HTTP routes for users."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, status

from app.core.config import settings
from app.modules.auth.router import get_auth_service
from app.modules.auth.service import (
    AuthProviderUnavailableError,
    AuthService,
    InvalidSessionError,
    SessionExpiredError,
    SessionNotFoundError,
    SessionRevokedError,
)
from app.modules.users.schemas import AuthenticatedUserResponse

router = APIRouter(prefix="/v1/users", tags=["users"])


@router.get("/health")
async def health() -> dict[str, str]:
    return {"module": "users", "status": "ok"}


@router.get("/me", response_model=AuthenticatedUserResponse)
async def me(
    request: Request,
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
) -> AuthenticatedUserResponse:
    try:
        return auth_service.get_current_user(
            request.cookies.get(settings.auth_session_cookie_name),
        )
    except AuthProviderUnavailableError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Serviço de autenticação indisponível.",
        ) from exc
    except (
        InvalidSessionError,
        SessionExpiredError,
        SessionNotFoundError,
        SessionRevokedError,
    ) as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sessão inválida.",
        ) from exc
