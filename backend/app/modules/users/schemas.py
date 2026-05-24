"""Pydantic schemas for users."""

from pydantic import BaseModel, ConfigDict


class AuthenticatedUserResponse(BaseModel):
    """User data that can be safely returned to the Angular frontend."""

    id: str
    keycloak_subject: str
    username: str
    name: str | None = None
    email: str | None = None
    roles: list[str]
    permissions: list[str]

    model_config = ConfigDict(from_attributes=True)
