"""
Test script to verify database connection and table creation
"""
import os
import sys
from pathlib import Path

# Add backend to path so we can import modules
sys.path.append(str(Path(__file__).parent))

from sqlmodel import select
from models import User, Task
from db import engine, get_session
from main import lifespan
from fastapi import FastAPI

def test_table_creation():
    """Test that tables can be created"""
    try:
        # Import SQLModel to access metadata
        from sqlmodel import SQLModel
        
        # Create all tables
        SQLModel.metadata.create_all(engine)
        print("Tables created successfully!")
        
        # Verify tables exist by trying to inspect them
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        print(f"Existing tables: {tables}")
        
        if 'user' in [table.lower() for table in tables] and 'task' in [table.lower() for table in tables]:
            print("✓ User and Task tables exist")
            return True
        else:
            print("✗ User or Task tables missing")
            return False
            
    except Exception as e:
        print(f"Error during table creation test: {e}")
        return False

if __name__ == "__main__":
    # Set a mock DATABASE_URL if not already set
    if not os.getenv("DATABASE_URL"):
        print("Setting mock DATABASE_URL for testing...")
        os.environ["DATABASE_URL"] = "sqlite:///./test_todo_app.db"  # Using SQLite for testing
    
    test_table_creation()