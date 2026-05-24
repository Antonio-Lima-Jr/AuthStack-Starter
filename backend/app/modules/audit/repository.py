"""Persistence access for audit events."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.audit import AuditContext
from app.modules.audit.models import AuditEvent


class AuditRepository:
    """Repository for append-only audit events."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def record(self, context: AuditContext) -> AuditEvent:
        event = AuditEvent(
            user_id=context.user_id,
            action=context.action,
            resource=context.resource,
            resource_id=context.resource_id,
            ip_address=context.ip_address,
            user_agent=context.user_agent,
            details=context.details,
        )
        self.db.add(event)
        self.db.flush()
        return event

    def list_recent(self, limit: int = 50) -> list[AuditEvent]:
        return list(
            self.db.scalars(
                select(AuditEvent).order_by(AuditEvent.created_at.desc()).limit(limit),
            ),
        )
