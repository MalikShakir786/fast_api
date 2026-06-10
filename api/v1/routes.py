from fastapi import APIRouter, HTTPException, Depends
from models.task_model import Task, TaskCreate
import models.database_model as database_model
from config import SessionLocal as session
from sqlalchemy.orm import Session

router = APIRouter(
    prefix="/api/v1", tags=["Tasks"])



def get_db():
    db = session()
    try:
        yield db
    finally: 
        db.close()

@router.get("/Task/GetAll")
def get_all_tasks(db: Session = Depends(get_db)):
    tasks = db.query(database_model.Task).all()
    return tasks

@router.post("/Task/Create")
def add_task(task: TaskCreate, db: Session = Depends(get_db)):
    
    try:
        db.add(database_model.Task(**task.model_dump()))
        db.commit()

        return {
            "message": "Task added successfully",
            "task": task
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
        
@router.put("/Task/Update")
def update_task(task: Task, db: Session = Depends(get_db)):
    task_to_update = db.query(database_model.Task).filter(database_model.Task.id == task.id).first()

    if task_to_update is None:
        raise HTTPException(status_code=404, detail="Task not found")

    task_to_update.title = task.title
    task_to_update.description = task.description
    task_to_update.priority = task.priority
    task_to_update.is_done = task.is_done
    
    db.commit()

    return {
        "message": "Task updated successfully",
        "task": task_to_update
    }

@router.get("/Task/Get/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(database_model.Task).filter(database_model.Task.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task

@router.delete('/Task/Delete/{task_id}')
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(database_model.Task).filter(database_model.Task.id == task_id).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()

    return {
        "message": "Task deleted successfully",
        "task": task
    }