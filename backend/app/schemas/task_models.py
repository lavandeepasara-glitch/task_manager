from pydantic import BaseModel
from typing import Optional
from enum import Enum
from datetime import datetime
from app.models.models import TaskStatus



class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    assigned_to: int

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Prepare report",
                "description": "Monthly sales report",
                "assigned_to": 3
            }
        }

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    assigned_to: int
    status: TaskStatus
    manager_id: int
    created_at: datetime

    class Config:
        from_attributes = True  
