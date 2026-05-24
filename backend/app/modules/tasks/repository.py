"""Persistence access for example tasks."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.tasks.models import Task
from app.modules.tasks.schemas import TaskCreate, TaskUpdate


class TaskRepository:
    """Repository for the replaceable task example."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def list_for_user(self, owner_id: str) -> list[Task]:
        return list(
            self.db.scalars(
                select(Task)
                .where(Task.owner_id == owner_id)
                .order_by(Task.created_at.desc()),
            ),
        )

    def get_for_user(self, task_id: str, owner_id: str) -> Task | None:
        return self.db.scalar(
            select(Task).where(Task.id == task_id, Task.owner_id == owner_id),
        )

    def create(self, owner_id: str, payload: TaskCreate) -> Task:
        task = Task(
            owner_id=owner_id,
            title=payload.title,
            description=payload.description,
        )
        self.db.add(task)
        self.db.flush()
        return task

    def update(self, task: Task, payload: TaskUpdate) -> Task:
        data = payload.model_dump(exclude_unset=True)
        for field, value in data.items():
            setattr(task, field, value)
        self.db.flush()
        return task

    def delete(self, task: Task) -> None:
        self.db.delete(task)
        self.db.flush()
