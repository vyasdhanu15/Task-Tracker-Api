
from model.task_model import Task

tasks = []



def create_task(task: Task):
    tasks.append(task)
    return task



def get_all_tasks(status=None):
    if status:
        return [task for task in tasks if task.status == status]

    return tasks



def get_task_by_id(task_id: int):
    for task in tasks:
        if task.task_id == task_id:
            return task

    return None


def update_task(task_id: int, updated_task: Task):
    for index, task in enumerate(tasks):
        if task.task_id == task_id:
            tasks[index] = Task(
                task_id=task_id,
                title=updated_task.title,
                description=updated_task.description,
                status=updated_task.status
            )
            return tasks[index]

    return None


def update_task_status(task_id: int, status: str):
    for task in tasks:
        if task.task_id == task_id:
            task.status = status
            return task

    return None


def delete_task(task_id: int):
    for task in tasks:
        if task.task_id == task_id:
            tasks.remove(task)
            return task

    return None
