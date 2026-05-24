"""HTTP routes for audit events."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.core.audit import AuditContext
from app.core.config import settings
from app.core.database import get_db
from app.core.exceptions import AuthorizationError
from app.core.permissions import PERMISSION_AUDIT_READ, ensure_permission
from app.modules.audit.models import AuditEvent
from app.modules.audit.repository import AuditRepository
from app.modules.audit.schemas import AuditEventResponse
from app.modules.auth.router import get_auth_service
from app.modules.auth.service import (
    AuthProviderUnavailableError,
    AuthService,
    InvalidSessionError,
    SessionExpiredError,
    SessionNotFoundError,
    SessionRevokedError,
)

router = APIRouter(prefix="/v1/audit", tags=["audit"])


@router.get("/health")
async def health() -> dict[str, str]:
    return {"module": "audit", "status": "ok"}


@router.get("/events", response_model=list[AuditEventResponse])
async def list_events(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
    limit: int = 50,
) -> list[AuditEvent]:
    try:
        user = auth_service.get_current_user(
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
    try:
        ensure_permission(user.permissions, PERMISSION_AUDIT_READ)
    except AuthorizationError as exc:
        AuditRepository(db).record(
            AuditContext(
                user_id=user.id,
                action="access_denied",
                resource="audit",
                ip_address=request.client.host if request.client else None,
                user_agent=request.headers.get("user-agent"),
                details=str(exc),
            ),
        )
        db.commit()
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Permissão insuficiente.",
        ) from exc
    return AuditRepository(db).list_recent(limit=limit)
