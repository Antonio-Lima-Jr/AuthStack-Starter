"""Pydantic schemas for roles."""

from pydantic import BaseModel, ConfigDict


class PermissionResponse(BaseModel):
    id: str
    name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)


class RoleResponse(BaseModel):
    id: str
    name: str
    description: str | None = None
    permissions: list[PermissionResponse] = []

    model_config = ConfigDict(from_attributes=True)
