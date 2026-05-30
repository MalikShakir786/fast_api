from fastapi import APIRouter, HTTPException
from models.task_model import Task
from utils.app_enums import Priority
from datetime import datetime
from config import session

router = APIRouter(
    prefix="/api/v1", tags=["Tasks"])

tasks = [
    Task(
        id=1,
        title="Task 1",
        description="Description 1",
        priority=Priority.LOW,
        created_at=datetime(2023, 1, 1, 0, 0, 0),
        is_done=False
    ),
    Task(
        id=2,
        title="Task 2",
        description="Description 2",
        priority=Priority.MEDIUM,
        created_at=datetime(2023, 1, 2, 0, 0, 0),
        is_done=False
    ),
    Task(
        id=3,
        title="Task 3",
        description="Description 3",
        priority=Priority.HIGH,
        created_at=datetime(2023, 1, 3, 0, 0, 0),
        is_done=False
    )
]

@router.get("/tasks")
def get_tasks():
    db = session()
    return tasks

@router.post("/tasks")
def add_task(task: Task):
    try:
        tasks.append(task)

        return {
            "message": "Task added successfully",
            "task": task
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
        
@router.put("/tasks/update")
def update_task(task: Task):
    task_to_update = next((t for t in tasks if t.id == task.id), None)

    if task_to_update is None:
        raise HTTPException(status_code=404, detail="Task not found")

    task_to_update.title = task.title
    task_to_update.description = task.description
    task_to_update.priority = task.priority
    task_to_update.is_done = task.is_done

    return {
        "message": "Task updated successfully",
        "task": task_to_update
    }

@router.get("/tasks/{task_id}")
def get_task(task_id: int):
    task = next((task for task in tasks if task.id == task_id), None)

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task

@router.delete('/tasks/{task_id}')
def delete_task(task_id: int):
    task = next((task for task in tasks if task.id == task_id), None)

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    tasks.remove(task)

    return {
        "message": "Task deleted successfully",
        "task": task
    }