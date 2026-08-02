from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.schemas.user import UserCreate

from app.core.security import hash_password
from app.api.deps import get_current_user

router = APIRouter()


@router.post("/")
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    new_user = User(
        tenant_id=user.tenant_id,
        name=user.name,
        email=user.email,
        phone=user.phone,
        password_hash=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User created successfully",
        "id": new_user.id
    }


@router.get("/")
def get_users(
    current_user: User = Depends(get_current_user)
):
    return {
        "message": "Protected Route",
        "logged_in_user": current_user.email
    }


@router.get("/me")
def get_me(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "tenant_id": current_user.tenant_id
    }