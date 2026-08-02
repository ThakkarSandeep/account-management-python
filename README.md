# Account Management SaaS

A multi-tenant SaaS-based Account Management and Expense Tracking platform built with FastAPI, SQLAlchemy, Alembic, and PostgreSQL.

This application helps individuals, freelancers, small businesses, and organizations manage daily income, expenses, categories, accounts, cash flow, and financial reports through a secure API-driven architecture.

---

## Features

### Current Features

- Multi-Tenant Architecture
- Tenant Management
- User Management
- PostgreSQL Database
- SQLAlchemy ORM
- Alembic Database Migrations
- Swagger API Documentation
- FastAPI Backend

### Upcoming Features

- JWT Authentication
- Role & Permission Management
- Categories Management
- Accounts Management
- Income Tracking
- Expense Tracking
- Cash Flow Reports
- Dashboard Analytics
- File Attachments
- Email Notifications
- Subscription Plans
- Audit Logs
- REST API
- Mobile App Support

---

## Tech Stack

### Backend

- Python 3.13+
- FastAPI
- SQLAlchemy 2.0
- Alembic
- Pydantic
- PostgreSQL

### Development Tools

- Uvicorn
- pgAdmin
- VS Code
- Git
- GitHub

---

## Project Structure

```text
account-management-python/
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── app/
│   │
│   ├── api/
│   │   └── v1/
│   │       └── users.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── db/
│   │   ├── base.py
│   │   ├── database.py
│   │   └── session.py
│   │
│   ├── models/
│   │   ├── tenant.py
│   │   ├── user.py
│   │   └── __init__.py
│   │
│   ├── schemas/
│   │   └── user.py
│   │
│   └── main.py
│
├── .env
├── alembic.ini
├── requirements.txt
└── README.md
```

---

## Database Schema

### Tenants

| Field | Type |
|---------|---------|
| id | Integer |
| name | String |
| status | String |
| created_at | DateTime |
| updated_at | DateTime |

---

### Users

| Field | Type |
|---------|---------|
| id | Integer |
| tenant_id | Integer |
| name | String |
| email | String |
| phone | String |
| password | String |
| verified_at | DateTime |

---

## Relationships

### Tenant

```python
Tenant -> hasMany(User)
```

### User

```python
User -> belongsTo(Tenant)
```

Laravel Equivalent:

```php
Tenant::hasMany(User::class);
User::belongsTo(Tenant::class);
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/account-management-python.git

cd account-management-python
```

### Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Create PostgreSQL Database

```sql
CREATE DATABASE account_management;
```

---

## Configure Environment

Create `.env`

```env
DATABASE_URL=postgresql://postgres:root@localhost:5432/account_management
```

---

## Run Migrations

Generate Migration

```bash
alembic revision --autogenerate -m "initial migration"
```

Apply Migration

```bash
alembic upgrade head
```

Current Migration

```bash
alembic current
```

Migration History

```bash
alembic history
```

---

## Start Application

```bash
uvicorn app.main:app --reload
```

---

## API Documentation

Swagger UI

```text
http://127.0.0.1:8000/docs
```

OpenAPI JSON

```text
http://127.0.0.1:8000/openapi.json
```

---

## Useful Commands

### Create Migration

```bash
alembic revision --autogenerate -m "migration name"
```

### Run Migration

```bash
alembic upgrade head
```

### Rollback One Version

```bash
alembic downgrade -1
```

### Show Current Version

```bash
alembic current
```

### Show History

```bash
alembic history
```

### Run Development Server

```bash
uvicorn app.main:app --reload
```

---

## Important Concepts

### FastAPI

A modern Python framework for building APIs.

Laravel Equivalent:

```php
Route::get('/users');
```

FastAPI:

```python
@router.get("/users")
```

---

### SQLAlchemy

ORM for Python.

Laravel Equivalent:

```php
User::all();
```

SQLAlchemy:

```python
db.query(User).all()
```

---

### Alembic

Database migration tool.

Laravel Equivalent:

```bash
php artisan migrate
```

Alembic:

```bash
alembic upgrade head
```

---

### Pydantic

Data validation and serialization.

Laravel Equivalent:

```php
FormRequest
```

FastAPI:

```python
class UserCreate(BaseModel):
    name: str
    email: EmailStr
```

---

## Learning Roadmap

### Phase 1

- Project Setup
- PostgreSQL
- SQLAlchemy
- Alembic
- Models
- Relationships

### Phase 2

- Schemas
- CRUD APIs
- Swagger

### Phase 3

- JWT Authentication
- Password Hashing
- Protected APIs

### Phase 4

- Categories
- Accounts
- Transactions

### Phase 5

- Dashboard
- Reports
- Analytics

### Phase 6

- Docker
- CI/CD
- AWS Deployment

---

## Target Audience

- Personal Finance Users
- Freelancers
- Small Businesses
- Organizations
- Learning FastAPI Developers

---

## License

MIT License

---

## Author

Sandeep Thakkar

Full Stack Developer

13+ Years Experience

Laravel | FastAPI | React | Node.js | AWS | PostgreSQL