from datetime import datetime, timedelta
from typing import Dict, List
from fastapi import HTTPException,status
import jwt
from app.core.config import settings


ROLE_PERMISSION_MAPPING : Dict[str,List[str]] = {
    "C-Level": ["general", "engineering", "finance", "marketing", "hr"],
    "Finance": ["general", "finance", "marketing"],
    "Marketing": ["general", "marketing"],
    "HR": ["general", "hr"],
    "Engineering": ["general", "engineering"],
    "Employee": ["general"]
}

MOCK_USERS = {
    "tony@finsolve.com": {"password": "password123", "role": "C-Level"},
    "finance@finsolve.com": {"password": "password123", "role": "Finance"},
    "hr@finsolve.com": {"password": "password123", "role": "HR"},
    "peter@finsolve.com": {"password": "password123", "role": "Engineering"},
    "marketing@finsolve.com": {"password": "password123", "role": "Marketing"},
    "employee@finsolve.com": {"password": "password123", "role": "Employee"},
}

def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp" : expire})
    encoded_jwt = jwt.encode(to_encode,settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    return encoded_jwt

def verify_token(token:str):
    try:
        payload = jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        role = payload.get('role')
        if role is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload")
        return role
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has expired")
    except jwt.PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials")

def get_allowed_departments(role:str) -> List[str]:
    return ROLE_PERMISSION_MAPPING.get(role,["general"])

