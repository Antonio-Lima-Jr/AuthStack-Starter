"""HTTP routes for the replaceable task example."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from sqlalchemy.orm import Session

from app.core.audit import AuditContext
from app.core.config import settings
from app.core.database import get_db
from app.core.exceptions import AuthorizationError
from app.core.permissions import (
    PERMISSION_TASKS_READ,
    PERMISSION_TASKS_WRITE,
    ensure_permission,
)
from app.modules.audit.repository import AuditRepository
from app.modules.auth.router import get_auth_service
from app.modules.auth.service import (
    AuthProviderUnavailableError,
    AuthService,
    InvalidSessionError,
    SessionExpiredError,
    SessionNotFoundError,
    SessionRevokedError,
)
from app.modules.tasks.models import Task
from app.modules.tasks.schemas import TaskCreate, TaskResponse, TaskUpdate
from app.modules.tasks.service import TaskNotFoundError, TaskService
from app.modules.users.schemas import AuthenticatedUserResponse

router = APIRouter(prefix="/v1/tasks", tags=["tasks"])


@router.get("/health")
async def health() -> dict[str, str]:
    return {"module": "tasks", "status": "ok"}


async def current_user(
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


def require_permission(
    db: Session,
    request: Request,
    user: AuthenticatedUserResponse,
    permission: str,
) -> None:
    try:
        ensure_permission(user.permissions, permission)
    except AuthorizationError as exc:
        AuditRepository(db).record(
            AuditContext(
                user_id=user.id,
                action="access_denied",
                resource="tasks",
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


@router.get("", response_model=list[TaskResponse])
async def list_tasks(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[AuthenticatedUserResponse, Depends(current_user)],
) -> list[Task]:
    require_permission(db, request, user, PERMISSION_TASKS_READ)
    return TaskService(db).list_tasks(user_id=user.id)


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    payload: TaskCreate,
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[AuthenticatedUserResponse, Depends(current_user)],
) -> Task:
    require_permission(db, request, user, PERMISSION_TASKS_WRITE)
    return TaskService(db).create_task(
        user_id=user.id,
        payload=payload,
        audit=_audit_context(request, user.id),
    )


@router.patch("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: str,
    payload: TaskUpdate,
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[AuthenticatedUserResponse, Depends(current_user)],
) -> Task:
    require_permission(db, request, user, PERMISSION_TASKS_WRITE)
    try:
        return TaskService(db).update_task(
            task_id=task_id,
            user_id=user.id,
            payload=payload,
            audit=_audit_context(request, user.id),
        )
    except TaskNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task não encontrada.",
        ) from exc


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: str,
    request: Request,
    response: Response,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[AuthenticatedUserResponse, Depends(current_user)],
) -> None:
    require_permission(db, request, user, PERMISSION_TASKS_WRITE)
    try:
        TaskService(db).delete_task(
            task_id=task_id,
            user_id=user.id,
            audit=_audit_context(request, user.id),
        )
    except TaskNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task não encontrada.",
        ) from exc
    response.status_code = status.HTTP_204_NO_CONTENT


def _audit_context(request: Request, user_id: str) -> AuditContext:
    return AuditContext(
        user_id=user_id,
        ip_address=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent"),
    )
