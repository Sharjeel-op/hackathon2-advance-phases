from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List, Optional
from pydantic import BaseModel
from db import get_session
from models import Task
from main import get_current_user

router = APIRouter(prefix="/api/tasks", tags=["tasks"])

# Pydantic models for request/response
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    pass

class TaskResponse(TaskBase):
    id: str
    user_id: str
    created_at: str
    updated_at: str

@router.post("/")
async def create_task(task: TaskCreate, current_user: dict = Depends(get_current_user), session: Session = Depends(get_session)):
    """
    Create new task for authenticated user
    """
    # Extract user_id from the authenticated user
    current_user_id = current_user["user_id"]
    
    # Create a new task instance
    db_task = Task(
        title=task.title,
        description=task.description,
        completed=task.completed,
        user_id=current_user_id
    )
    
    # Add to database
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    
    # Return the created task
    return TaskResponse(
        id=db_task.id,
        user_id=db_task.user_id,
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        created_at=str(db_task.created_at),
        updated_at=str(db_task.updated_at)
    )

@router.get("/")
async def list_tasks(current_user: dict = Depends(get_current_user), session: Session = Depends(get_session)):
    """
    List authenticated user's tasks
    """
    # Extract user_id from the authenticated user
    current_user_id = current_user["user_id"]
    
    # Query tasks for the authenticated user
    statement = select(Task).where(Task.user_id == current_user_id)
    tasks = session.exec(statement).all()
    
    # Convert to response format
    return [
        TaskResponse(
            id=task.id,
            user_id=task.user_id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            created_at=str(task.created_at),
            updated_at=str(task.updated_at)
        ) for task in tasks
    ]

@router.get("/{task_id}")
async def get_task(task_id: str, current_user: dict = Depends(get_current_user), session: Session = Depends(get_session)):
    """
    Get specific task by ID
    """
    # Extract user_id from the authenticated user
    current_user_id = current_user["user_id"]
    
    # Query for the specific task belonging to the user
    statement = select(Task).where(Task.id == task_id, Task.user_id == current_user_id)
    db_task = session.exec(statement).first()
    
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    return TaskResponse(
        id=db_task.id,
        user_id=db_task.user_id,
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        created_at=str(db_task.created_at),
        updated_at=str(db_task.updated_at)
    )

@router.put("/{task_id}")
async def update_task(task_id: str, task: TaskUpdate, current_user: dict = Depends(get_current_user), session: Session = Depends(get_session)):
    """
    Update specific task by ID
    """
    # Extract user_id from the authenticated user
    current_user_id = current_user["user_id"]
    
    # Query for the specific task belonging to the user
    statement = select(Task).where(Task.id == task_id, Task.user_id == current_user_id)
    db_task = session.exec(statement).first()
    
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    # Update the task properties
    db_task.title = task.title
    db_task.description = task.description
    db_task.completed = task.completed
    
    # Commit changes
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    
    return TaskResponse(
        id=db_task.id,
        user_id=db_task.user_id,
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        created_at=str(db_task.created_at),
        updated_at=str(db_task.updated_at)
    )

@router.patch("/{task_id}/complete")
async def update_task_completion(task_id: str, completed: bool, current_user: dict = Depends(get_current_user), session: Session = Depends(get_session)):
    """
    Toggle completed status of a task
    """
    # Extract user_id from the authenticated user
    current_user_id = current_user["user_id"]
    
    # Query for the specific task belonging to the user
    statement = select(Task).where(Task.id == task_id, Task.user_id == current_user_id)
    db_task = session.exec(statement).first()
    
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    # Update the completed status
    db_task.completed = completed
    
    # Commit changes
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    
    return TaskResponse(
        id=db_task.id,
        user_id=db_task.user_id,
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        created_at=str(db_task.created_at),
        updated_at=str(db_task.updated_at)
    )

@router.delete("/{task_id}")
async def delete_task(task_id: str, current_user: dict = Depends(get_current_user), session: Session = Depends(get_session)):
    """
    Delete specific task by ID
    """
    # Extract user_id from the authenticated user
    current_user_id = current_user["user_id"]
    
    # Query for the specific task belonging to the user
    statement = select(Task).where(Task.id == task_id, Task.user_id == current_user_id)
    db_task = session.exec(statement).first()
    
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    # Delete the task
    session.delete(db_task)
    session.commit()
    
    return {"message": "Task deleted successfully"}