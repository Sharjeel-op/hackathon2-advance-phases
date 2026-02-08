"""
Simple test to verify database connection
"""
import os
import sys
from pathlib import Path

# Add backend to path so we can import modules
sys.path.append(str(Path(__file__).parent))

from db import engine

def test_db_connection():
    try:
        # Try to connect to the database
        with engine.connect() as conn:
            print("Database connection successful!")
            # Execute a simple query
            result = conn.execute("SELECT 1")
            print(f"Query result: {result.fetchone()}")
            return True
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False

if __name__ == "__main__":
    # Check if DATABASE_URL is set
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("Warning: DATABASE_URL environment variable not set.")
        print("Using a mock connection string for testing purposes.")
        os.environ["DATABASE_URL"] = "postgresql://mock_user:mock_password@mock_host:5432/mock_db"
    
    test_db_connection()