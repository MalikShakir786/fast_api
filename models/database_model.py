from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, Boolean

Base = declarative_base()
class Task(Base):
    
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    title =  Column(String)
    description =  Column(String)
    priority = Column(Integer)
    created_at = Column(DateTime)
    is_done = Column(Boolean)