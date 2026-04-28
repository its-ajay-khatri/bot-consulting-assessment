from passlib.context import CryptContext
from app.db import users_col
from datetime import datetime
from bson import ObjectId
import hashlib
from passlib.context import CryptContext

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

# 🔐 Hash password
def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str):
    return pwd_context.verify(password, hashed)

def create_user(username: str, password: str):
    if users_col.find_one({"username": username}):
        return None

    user = {
        "username": username,
        "hashed_password": hash_password(password),
        "created_at": datetime.utcnow()
    }
    res = users_col.insert_one(user)
    return str(res.inserted_id)

def authenticate_user(username: str, password: str):
    user = users_col.find_one({"username": username})
    if not user:
        return None
    if not verify_password(password, user["hashed_password"]):
        return None
    return str(user["_id"])