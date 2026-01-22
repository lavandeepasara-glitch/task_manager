from fastapi import APIRouter, Depends, HTTPException,Query
from sqlalchemy.orm import Session
from typing import List

from app.core.dependencies import get_db
from app.schemas.task_models import TaskCreate, TaskResponse
from app.models import models

router = APIRouter(prefix="/tasks", tags=["Tasks"])

# 1. CREATE TASK (Manager Requirement)
@router.post("/create-task", response_model=TaskResponse)
def create_task(task_in: TaskCreate, db: Session = Depends(get_db)):
    """
    Creates a new task.
    In production, manager_id will be extracted from the JWT token.
    """
    new_task = models.Task(
        title=task_in.title,
        description=task_in.description,
        assigned_to=task_in.assigned_to,
        manager_id=1,  # Temporary placeholder for testing
        status=models.TaskStatus.ASSIGNED
    )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

# 2. VIEW TASKS (Employee/Manager Requirement)
@router.get("/view-task", response_model=List[TaskResponse])
def get_all_tasks(db: Session = Depends(get_db)):
    """
    Fetches all tasks from the MariaDB database.
    """
    return db.query(models.Task).all()

# 3. UPDATE TASK STATUS (Employee Requirement: ACCEPT/REJECT/START/COMPLETE)
@router.patch("/{task_id}/task-status", response_model=TaskResponse)
def update_task_status(
    task_id: int,
    new_status: models.TaskStatus=Query(...,description="New status for the task"),
    db: Session = Depends(get_db)
):
    """
    Updates the status of a specific task based on the Task Lifecycle.
    """
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db_task.status = new_status
    db.commit()
    db.refresh(db_task)
    return db_task