from sqlmodel import create_engine
import os
from typing import Generator
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL")

# For development, if DATABASE_URL is not set or is empty, use a local SQLite database
if not DATABASE_URL:
    DATABASE_URL = "sqlite:///./todo_dev.db"
    print("Using local SQLite database for development")

# Create the database engine
# For SQLite, we need to add connect_args={"check_same_thread": False} for threading
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL, echo=True, connect_args={"check_same_thread": False})
else:
    engine = create_engine(DATABASE_URL, echo=True)

def get_session():
    """Dependency to get database session"""
    from sqlmodel import Session
    with Session(engine) as session:
        yield session