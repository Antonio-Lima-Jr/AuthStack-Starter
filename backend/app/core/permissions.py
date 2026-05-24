"""Backend authorization helpers."""

from collections.abc import Iterable

from app.core.exceptions import AuthorizationError

ROLE_ADMIN = "ADMIN"
ROLE_USER = "USER"

PERMISSION_TASKS_READ = "tasks:read"
PERMISSION_TASKS_WRITE = "tasks:write"
PERMISSION_AUDIT_READ = "audit:read"
PERMISSION_USERS_READ = "users:read"
PERMISSION_ROLES_READ = "roles:read"

DEFAULT_ROLE_PERMISSIONS: dict[str, set[str]] = {
    ROLE_ADMIN: {
        PERMISSION_TASKS_READ,
        PERMISSION_TASKS_WRITE,
        PERMISSION_AUDIT_READ,
        PERMISSION_USERS_READ,
        PERMISSION_ROLES_READ,
    },
    ROLE_USER: {
        PERMISSION_TASKS_READ,
        PERMISSION_TASKS_WRITE,
    },
}


def permissions_for_roles(roles: Iterable[str]) -> list[str]:
    """Return sorted permissions granted by the provided role names."""
    permissions: set[str] = set()
    for role in roles:
        permissions.update(DEFAULT_ROLE_PERMISSIONS.get(role, set()))
    return sorted(permissions)


def ensure_permission(permissions: Iterable[str], required: str) -> None:
    """Raise when the permission set does not include the required permission."""
    if required not in set(permissions):
        raise AuthorizationError(f"Missing permission: {required}")
