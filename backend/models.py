from sqlmodel import SQLModel, Field
from datetime import datetime
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class User(SQLModel, table=True):
    """
    User model for authentication.
    Note: Most authentication handled by Better Auth, but we still need
    a minimal user representation for database relationships.
    """
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    email: str = Field(unique=True, nullable=False)
    hashed_password: str = Field(nullable=False)
    created_at: datetime = Field(default=lambda: datetime.now(), nullable=False)
    updated_at: datetime = Field(default=lambda: datetime.now(), nullable=False)


class Task(SQLModel, table=True):
    """
    Task model representing a user's todo item.
    """
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    user_id: str = Field(nullable=False)  # Foreign key to User (simplified)
    title: str = Field(nullable=False)  # Will set min/max length in validation
    description: str = Field(nullable=True, default=None)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default=lambda: datetime.now(), nullable=False)
    updated_at: datetime = Field(default=lambda: datetime.now(), nullable=False)