from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.tenant import Tenant
from app.schemas.tenant import TenantCreate

router = APIRouter()

@router.post("/")
def create_tenant(
    tenant: TenantCreate, 
    db: Session = Depends(get_db)
):      
    new_tenant = Tenant(name=tenant.name, status=tenant.status)
    
    db.add(new_tenant)
    db.commit()
    db.refresh(new_tenant)
    
    return {
        "message": "Tenant created successfully",
        "data": {
            "id": new_tenant.id,
            "name": new_tenant.name
        }
    }

   
@router.get("/")
def get_tenants():
    return {"message": "Tenant endpoint is working!"}