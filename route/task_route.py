
from fastapi import APIRouter, HTTPException
from typing import Optional, Literal
from pydantic import BaseModel

from model.task_model import Task

from controller.task_controller import (
    create_task,
    get_all_tasks,
    get_task_by_id,
    update_task,
    update_task_status,
    delete_task
)

router = APIRouter()


class TaskStatusUpdate(BaseModel):
    status: Literal["pending", "in progress", "completed"]


@router.post("/tasks")
def add_task(task: Task):
    return create_task(task)


@router.get("/tasks")
def list_tasks(
    status: Optional[Literal["pending", "in progress", "completed"]] = None
):
    return get_all_tasks(status)


@router.get("/tasks/{task_id}")
def get_single_task(task_id: int):
    task = get_task_by_id(task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@router.put("/tasks/{task_id}")
def edit_task(task_id: int, task: Task):
    updated_task = update_task(task_id, task)

    if updated_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return updated_task


@router.patch("/tasks/{task_id}/status")
def change_task_status(task_id: int, update: TaskStatusUpdate):
    updated_task = update_task_status(task_id, update.status)

    if updated_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return updated_task


@router.delete("/tasks/{task_id}")
def remove_task(task_id: int):
    deleted_task = delete_task(task_id)

    if deleted_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task deleted successfully",
        "deleted_task": deleted_task
    }
