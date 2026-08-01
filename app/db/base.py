from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass

# import models here for Alembic setup
from app.models.tenant import Tenant
from  app.models.user import User