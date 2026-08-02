from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    tenant_id: int
    name: str
    email: EmailStr
    phone: str |  None = None
    password: str
    
class UserResponse(BaseModel):
    id: int
    tenant_id: int
    name: str
    email: EmailStr
    phone: str |  None = None

    class Config:
        from_attributes = True    