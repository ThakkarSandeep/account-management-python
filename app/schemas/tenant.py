from pydantic import BaseModel

class TenantCreate(BaseModel):
    name: str
    status: str = "active"
    
class TenantResponse(BaseModel):
    id: int
    name: str
    status: str

    class Config:
        from_attributes = True    