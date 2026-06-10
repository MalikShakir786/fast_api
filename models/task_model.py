from pydantic import BaseModel
from datetime import datetime
from utils.app_enums import Priority

class Task(BaseModel):
    id: int
    title: str
    description: str
    priority: Priority
    created_at: datetime
    is_done: bool
    
class TaskCreate(BaseModel):
    title: str
    description: str
    priority: int
    created_at: datetime
    is_done: bool = False