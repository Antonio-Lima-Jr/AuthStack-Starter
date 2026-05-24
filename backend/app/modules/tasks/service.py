"""Business rules for example tasks."""

from sqlalchemy.orm import Session

from app.core.audit import AuditContext
from app.modules.audit.repository import AuditRepository
from app.modules.tasks.models import Task
from app.modules.tasks.repository import TaskRepository
from app.modules.tasks.schemas import TaskCreate, TaskUpdate


class TaskNotFoundError(Exception):
    """Raised when a task does not exist for the current user."""


class TaskService:
    """Protected CRUD for the replaceable task example."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.tasks = TaskRepository(db)
        self.audit = AuditRepository(db)

    def list_tasks(self, user_id: str) -> list[Task]:
        return self.tasks.list_for_user(owner_id=user_id)

    def create_task(
        self,
        user_id: str,
        payload: TaskCreate,
        audit: AuditContext,
    ) -> Task:
        task = self.tasks.create(owner_id=user_id, payload=payload)
        self.audit.record(
            AuditContext(
                user_id=user_id,
                action="task_created",
                resource="tasks",
                resource_id=task.id,
                ip_address=audit.ip_address,
                user_agent=audit.user_agent,
            ),
        )
        self.db.commit()
        self.db.refresh(task)
        return task

    def update_task(
        self,
        task_id: str,
        user_id: str,
        payload: TaskUpdate,
        audit: AuditContext,
    ) -> Task:
        task = self.tasks.get_for_user(task_id=task_id, owner_id=user_id)
        if task is None:
            raise TaskNotFoundError
        task = self.tasks.update(task=task, payload=payload)
        self.audit.record(
            AuditContext(
                user_id=user_id,
                action="task_updated",
                resource="tasks",
                resource_id=task.id,
                ip_address=audit.ip_address,
                user_agent=audit.user_agent,
            ),
        )
        self.db.commit()
        self.db.refresh(task)
        return task

    def delete_task(self, task_id: str, user_id: str, audit: AuditContext) -> None:
        task = self.tasks.get_for_user(task_id=task_id, owner_id=user_id)
        if task is None:
            raise TaskNotFoundError
        self.tasks.delete(task)
        self.audit.record(
            AuditContext(
                user_id=user_id,
                action="task_deleted",
                resource="tasks",
                resource_id=task_id,
                ip_address=audit.ip_address,
                user_agent=audit.user_agent,
            ),
        )
        self.db.commit()
