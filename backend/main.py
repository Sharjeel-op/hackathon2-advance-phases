from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, status, Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import os
import jwt
from datetime import datetime, timedelta
from typing import Optional
from sqlmodel import SQLModel

# Import database engine and models
from db import engine
from models import User, Task

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create all tables on startup
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(lifespan=lifespan, title="Todo API", version="1.0.0")

# JWT Configuration
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET")
ALGORITHM = "HS256"
security = HTTPBearer()

def verify_jwt_token(token: str) -> Optional[dict]:
    """
    Verify JWT token and extract payload
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

async def get_current_user(authorization: str = Header(...)):
    """
    Dependency to get current user from JWT token in Authorization header
    """
    # Extract token from "Bearer <token>" format
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authorization header format",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = authorization[7:]  # Remove "Bearer " prefix
    payload = verify_jwt_token(token)
    
    # Extract user_id from token
    user_id = payload.get("userId") or payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # In a real implementation, you would fetch user details from the database
    # For now, we just return the user_id from the token
    return {"user_id": user_id}

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo API"}

# Include routes
from routes import tasks
app.include_router(tasks.router)

@app.get("/protected")
def protected_route(current_user: dict = Depends(get_current_user)):
    """
    A dummy protected route to test JWT functionality
    """
    return {"message": "Access granted", "user_id": current_user["user_id"]}