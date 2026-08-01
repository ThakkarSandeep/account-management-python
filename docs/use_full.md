# Python file run: python main.py

#3Fast API run: 
uvicorn app.main:app --reload
http://127.0.0.1:8000

# Swagger:
http://127.0.0.1:8000/docs


# Initialize Alembic
alembic init alembic

You should get:
alembic/
alembic.ini


# Create First Migration
alembic revision --autogenerate -m "create tenants table"

# Learning Moment

You already know Laravel.

Think of this mapping:

| Laravel                    | SQLAlchemy           |
| -------------------------- | -------------------- |
| Model                      | Model                |
| hasMany()                  | relationship()       |
| belongsTo()                | relationship()       |
| foreignId()->constrained() | ForeignKey()         |
| migrate                    | alembic upgrade head |
