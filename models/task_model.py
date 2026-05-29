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
    
    # def __init__(self, id: int, title: str, description: str, priority: Priority, created_at: datetime):
    #     self.id = id
    #     self.title = title
    #     self.description = description
    #     self.priority = priority
    #     self.created_at = created_at
        