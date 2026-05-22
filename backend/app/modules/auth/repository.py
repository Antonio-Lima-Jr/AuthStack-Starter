"""Persistence access for authentication sessions."""

from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.auth.models import AuthSession


class AuthSessionRepository:
    """Repository for backend-owned auth sessions."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def create_session(self, session: AuthSession) -> AuthSession:
        self.db.add(session)
        self.db.flush()
        return session

    def get_session_by_id(self, session_id: str) -> AuthSession | None:
        return self.db.scalar(select(AuthSession).where(AuthSession.id == session_id))

    def update_session_tokens(
        self,
        session: AuthSession,
        access_token_encrypted: str,
        refresh_token_encrypted: str,
        id_token_encrypted: str | None,
        access_token_expires_at: datetime,
        refresh_token_expires_at: datetime,
    ) -> AuthSession:
        session.access_token_encrypted = access_token_encrypted
        session.refresh_token_encrypted = refresh_token_encrypted
        session.id_token_encrypted = id_token_encrypted
        session.access_token_expires_at = access_token_expires_at
        session.refresh_token_expires_at = refresh_token_expires_at
        self.db.flush()
        return session

    def mark_session_as_used(self, session: AuthSession) -> AuthSession:
        session.last_used_at = datetime.now(UTC)
        self.db.flush()
        return session

    def revoke_session(self, session: AuthSession) -> AuthSession:
        session.revoked_at = datetime.now(UTC)
        self.db.flush()
        return session

    def revoke_user_sessions(self, user_id: str) -> None:
        now = datetime.now(UTC)
        sessions = self.db.scalars(
            select(AuthSession).where(
                AuthSession.user_id == user_id,
                AuthSession.revoked_at.is_(None),
            ),
        )
        for session in sessions:
            session.revoked_at = now
        self.db.flush()
