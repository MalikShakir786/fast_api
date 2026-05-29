from fastapi import APIRouter
from models.task_model import Task
from utils.app_enums import Priority
from datetime import datetime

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
    return tasks

@router.post("/tasks")
def add_task():
    return {"task": "task added"}

@router.get("/tasks/{task_id}")
def get_task(task_id: int): 
    return {"task": f"task {task_id}"}