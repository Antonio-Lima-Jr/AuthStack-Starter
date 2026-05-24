"""HTTP routes for auth."""

from typing import Annotated

from fastapi import (
    APIRouter,
    Cookie,
    Depends,
    HTTPException,
    Request,
    Response,
    status,
)
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db
from app.core.keycloak import KeycloakClient
from app.core.security import TokenCipher
from app.modules.auth.schemas import (
    LoginRequest,
    LoginResponse,
    MessageResponse,
    ProtectedCheckResponse,
)
from app.modules.auth.service import (
    AuthProviderUnavailableError,
    AuthService,
    InvalidLoginError,
    InvalidSessionError,
    RequestMetadata,
    SessionExpiredError,
    SessionNotFoundError,
    SessionRevokedError,
)
from app.modules.users.schemas import AuthenticatedUserResponse

router = APIRouter(prefix="/v1/auth", tags=["auth"])


@router.get("/health")
async def health() -> dict[str, str]:
    return {"module": "auth", "status": "ok"}


async def get_keycloak_client() -> KeycloakClient:
    return KeycloakClient()


async def get_token_cipher() -> TokenCipher:
    return TokenCipher.from_settings()


async def get_auth_service(
    db: Annotated[Session, Depends(get_db)],
    keycloak: Annotated[KeycloakClient, Depends(get_keycloak_client)],
    token_cipher: Annotated[TokenCipher, Depends(get_token_cipher)],
) -> AuthService:
    return AuthService(db=db, keycloak=keycloak, token_cipher=token_cipher)


async def session_cookie(
    authstack_session_id: Annotated[
        str | None, Cookie(alias=settings.auth_session_cookie_name)
    ] = None,
) -> str | None:
    return authstack_session_id


@router.post("/login", response_model=LoginResponse)
async def login(
    payload: LoginRequest,
    request: Request,
    response: Response,
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
) -> LoginResponse:
    metadata = RequestMetadata(
        user_agent=request.headers.get("user-agent"),
        ip_address=request.client.host if request.client else None,
    )
    try:
        session, user = auth_service.login(payload, metadata)
    except InvalidLoginError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário ou senha inválidos.",
        ) from exc
    except AuthProviderUnavailableError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Serviço de autenticação indisponível.",
        ) from exc

    response.set_cookie(
        key=settings.auth_session_cookie_name,
        value=session.id,
        max_age=settings.auth_session_ttl_minutes * 60,
        httponly=True,
        secure=settings.auth_session_cookie_secure,
        samesite=settings.auth_session_cookie_samesite,
        path="/",
    )
    return LoginResponse(user=user)


@router.get("/me", response_model=AuthenticatedUserResponse)
async def me(
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
    session_id: Annotated[str | None, Depends(session_cookie)],
) -> AuthenticatedUserResponse:
    return _current_user_or_401(auth_service, session_id)


@router.post("/refresh", response_model=MessageResponse)
async def refresh(
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
    session_id: Annotated[str | None, Depends(session_cookie)],
) -> MessageResponse:
    try:
        auth_service.refresh_session(session_id)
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
        raise _session_http_exception(exc) from exc
    return MessageResponse(message="Sessão renovada com sucesso.")


@router.post("/logout", response_model=MessageResponse)
async def logout(
    response: Response,
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
    session_id: Annotated[str | None, Depends(session_cookie)],
) -> MessageResponse:
    auth_service.logout(session_id)
    response.delete_cookie(
        key=settings.auth_session_cookie_name,
        path="/",
        secure=settings.auth_session_cookie_secure,
        samesite=settings.auth_session_cookie_samesite,
        httponly=True,
    )
    return MessageResponse(message="Logout realizado com sucesso.")


@router.get("/protected-check", response_model=ProtectedCheckResponse)
async def protected_check(
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
    session_id: Annotated[str | None, Depends(session_cookie)],
) -> ProtectedCheckResponse:
    user = _current_user_or_401(auth_service, session_id)
    return ProtectedCheckResponse(status="ok", user=user)


def _current_user_or_401(
    auth_service: AuthService,
    session_id: str | None,
) -> AuthenticatedUserResponse:
    try:
        return auth_service.get_current_user(session_id)
    except (
        InvalidSessionError,
        SessionExpiredError,
        SessionNotFoundError,
        SessionRevokedError,
    ) as exc:
        raise _session_http_exception(exc) from exc
    except AuthProviderUnavailableError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Serviço de autenticação indisponível.",
        ) from exc


def _session_http_exception(exc: Exception) -> HTTPException:
    if isinstance(exc, SessionNotFoundError):
        detail = "Sessão não encontrada."
    elif isinstance(exc, SessionExpiredError):
        detail = "Sessão expirada."
    elif isinstance(exc, SessionRevokedError):
        detail = "Sessão revogada."
    else:
        detail = "Sessão inválida."
    return HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=detail)
