"""Tests for protected example tasks."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.audit.models import AuditEvent
from tests.conftest import LocalASGIClient


def login(client: LocalASGIClient) -> None:
    response = client.post(
        "/v1/auth/login",
        json={"username": "admin", "password": "admin123"},
    )
    assert response.status_code == 200


def test_tasks_require_session(client: LocalASGIClient) -> None:
    response = client.get("/v1/tasks")

    assert response.status_code == 401


def test_authenticated_user_can_manage_tasks(
    client: LocalASGIClient,
    db_session: Session,
) -> None:
    login(client)

    create_response = client.post(
        "/v1/tasks",
        json={"title": "Primeira task", "description": "Exemplo substituível"},
    )

    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    list_response = client.get("/v1/tasks")
    assert list_response.status_code == 200
    assert list_response.json()[0]["title"] == "Primeira task"

    update_response = client.patch(
        f"/v1/tasks/{task_id}",
        json={"completed": True},
    )
    assert update_response.status_code == 200
    assert update_response.json()["completed"] is True

    delete_response = client.delete(f"/v1/tasks/{task_id}")
    assert delete_response.status_code == 204

    audit_actions = set(db_session.scalars(select(AuditEvent.action)))
    assert {"task_created", "task_updated", "task_deleted"} <= audit_actions
