from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from  app.schemas.user import UserCreate

from app.core.security import hash_password

router = APIRouter()

@router.post("/")
def create_user(
    user: UserCreate, db: Session = Depends(get_db)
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
def get_users():
    return {"message": "User endpoint is working!"}