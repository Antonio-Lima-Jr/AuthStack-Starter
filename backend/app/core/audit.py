"""Audit event helpers."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AuditContext:
    """Metadata captured with auditable backend actions."""

    user_id: str | None = None
    action: str = ""
    resource: str = ""
    resource_id: str | None = None
    ip_address: str | None = None
    user_agent: str | None = None
    details: str | None = None
