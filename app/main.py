from  fastapi import FastAPI

from app.api.v1.user import router as users_router
from app.api.v1.tenant import router as tenants_router

from app.api.v1.auth import router as auth_router




app = FastAPI(
    title="Account Management SAAS",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Welcome to the Account Management SAAS API!"}

app.include_router(
    users_router, prefix="/users", tags=["Users"]
)
app.include_router(
    tenants_router, prefix="/tenants", tags=["Tenants"]
)
app.include_router(
    auth_router, prefix="/auth", tags=["Auth"]
)