"""Pydantic schemas for auth."""

from pydantic import BaseModel, Field

from app.modules.users.schemas import AuthenticatedUserResponse


class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=150)
    password: str = Field(min_length=1, max_length=256)


class LoginResponse(BaseModel):
    user: AuthenticatedUserResponse


class MessageResponse(BaseModel):
    message: str


class ProtectedCheckResponse(BaseModel):
    status: str
    user: AuthenticatedUserResponse
