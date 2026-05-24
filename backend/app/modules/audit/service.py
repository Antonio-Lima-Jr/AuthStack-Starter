"""Business rules for audit events."""

from sqlalchemy.orm import Session

from app.core.audit import AuditContext
from app.modules.audit.models import AuditEvent
from app.modules.audit.repository import AuditRepository


class AuditService:
    """Record and read audit events."""

    def __init__(self, db: Session) -> None:
        self.repository = AuditRepository(db)

    def record(self, context: AuditContext) -> AuditEvent:
        return self.repository.record(context)

    def list_recent(self, limit: int = 50) -> list[AuditEvent]:
        return self.repository.list_recent(limit=limit)
