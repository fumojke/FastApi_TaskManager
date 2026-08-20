from uuid import uuid4
from fastapi import FastAPI, status, APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/tasks", tags=["Tasks"])


class TaskSchema(BaseModel):
    id: str
    title: str
    completed: bool


class TaskCreateSchema(BaseModel):
    title: str


class TaskUpdateSchema(BaseModel):
    title: str | None = None
    completed: bool | None = None


tasks: list[TaskSchema] = []


@router.get("")
def read_tasks() -> list[TaskSchema]:
    return tasks


@router.post("", status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreateSchema) -> TaskSchema:
    new_task = TaskSchema(id=str(uuid4()), title=payload.title, completed=False)

    tasks.append(new_task)
    return new_task


@router.patch("/{task_id}")
def update_task(task_id: str, payload: TaskUpdateSchema):
    for task in tasks:
        if task.id == task_id:
            if payload.title:
                task.title = payload.title
            if payload.completed is not None:
                task.completed = payload.completed

            return tasks


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(task_id):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
