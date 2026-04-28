from fastapi import APIRouter, HTTPException
from app.services.auth_service import create_user, authenticate_user

router = APIRouter()


# 🆕 Signup
@router.post("/signup")
def signup(payload: dict):
    username = payload.get("username")
    password = payload.get("password")

    if not username or not password:
        raise HTTPException(status_code=400, detail="Missing fields")

    user_id = create_user(username, password)

    if not user_id:
        raise HTTPException(status_code=400, detail="User already exists")

    return {
        "message": "User created successfully",
        "user_id": user_id
    }


# 🔑 Login
@router.post("/login")
def login(payload: dict):
    username = payload.get("username")
    password = payload.get("password")

    user_id = authenticate_user(username, password)

    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "message": "Login successful",
        "user_id": user_id
    }