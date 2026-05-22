"""Persistence access for users."""

import json

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.keycloak import KeycloakIdentity
from app.modules.users.models import User


class UserRepository:
    """Persistence access for minimal local users."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, user_id: str) -> User | None:
        return self.db.get(User, user_id)

    def get_by_keycloak_subject(self, subject: str) -> User | None:
        return self.db.scalar(
            select(User).where(User.keycloak_subject == subject),
        )

    def sync_from_keycloak(self, identity: KeycloakIdentity) -> User:
        user = self.get_by_keycloak_subject(identity.subject)
        roles_json = json.dumps(identity.roles)

        if user is None:
            user = User(
                keycloak_subject=identity.subject,
                username=identity.username,
                name=identity.name,
                email=identity.email,
                roles_json=roles_json,
                is_active=True,
            )
            self.db.add(user)
            self.db.flush()
            return user

        user.username = identity.username
        user.name = identity.name
        user.email = identity.email
        user.roles_json = roles_json
        user.is_active = True
        self.db.flush()
        return user
