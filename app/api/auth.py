from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.auth import (
    RegisterRequest,
    LoginRequest
)

from app.services.auth_service import (
    register_user,
    login_user
)

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register(
    payload: RegisterRequest,
    db: Session = Depends(get_db)
):
    try:
        user = register_user(
            db,
            payload.name,
            payload.email,
            payload.password
        )

        return {
            "message": "User registered",
            "user_id": user.id
        }

    except Exception as ex:
        raise HTTPException(
            status_code=400,
            detail=str(ex)
        )


@router.post("/login")
def login(
    payload: LoginRequest,
    db: Session = Depends(get_db)
):
    token = login_user(
        db,
        payload.email,
        payload.password
    )

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    return {
        "access_token": token,
        "token_type": "bearer"
    }