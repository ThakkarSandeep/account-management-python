# Account Management SaaS

A Multi-Tenant SaaS-based Account Management and Expense Tracking platform built with FastAPI, SQLAlchemy, Alembic, PostgreSQL, and JWT Authentication.

This platform helps individuals, freelancers, startups, and businesses manage financial records, income, expenses, categories, accounts, and reports in a secure and scalable architecture.

---

# Project Status

## Completed Features

- Multi-Tenant Architecture
- Tenant Management API
- User Management API
- JWT Authentication
- Password Hashing (bcrypt)
- Protected APIs
- Current Logged-In User Endpoint (`/users/me`)
- PostgreSQL Database
- SQLAlchemy ORM
- Alembic Migrations
- Swagger Documentation
- OpenAPI Documentation

## Upcoming Features

- Categories Module
- Accounts Module
- Transactions Module
- Dashboard Analytics
- Reports
- Role & Permission System
- Email Verification
- Password Reset
- Refresh Tokens
- Subscription Plans
- Audit Logs
- Docker Support
- AWS Deployment

---

# Technology Stack

## Backend

- Python 3.13+
- FastAPI
- SQLAlchemy 2.0
- Alembic
- Pydantic
- PostgreSQL
- JWT Authentication
- Passlib (bcrypt)

## Development Tools

- VS Code
- pgAdmin 4
- Git
- GitHub
- Postman
- Swagger UI

---

# Project Structure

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
│   │   ├── deps.py
│   │   │
│   │   └── v1/
│   │       ├── auth.py
│   │       ├── tenant.py
│   │       └── user.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── security.py
│   │
│   ├── db/
│   │   ├── database.py
│   │   ├── session.py
│   │   ├── base.py
│   │   └── base_class.py
│   │
│   ├── models/
│   │   ├── tenant.py
│   │   ├── user.py
│   │   └── __init__.py
│   │
│   ├── schemas/
│   │   ├── auth.py
│   │   ├── tenant.py
│   │   └── user.py
│   │
│   └── main.py
│
├── .env
├── alembic.ini
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Database Schema

## Tenants Table

| Column | Type |
|----------|----------|
| id | Integer |
| name | String |
| status | String |
| created_at | DateTime |
| updated_at | DateTime |

---

## Users Table

| Column | Type |
|----------|----------|
| id | Integer |
| tenant_id | Integer |
| name | String |
| email | String |
| phone | String |
| password_hash | String |
| verified_at | DateTime |

---

# Database Relationships

## Tenant → Users

```python
Tenant.users
```

One Tenant can have multiple Users.

## User → Tenant

```python
User.tenant
```

Each User belongs to one Tenant.

### Laravel Equivalent

```php
Tenant::hasMany(User::class);

User::belongsTo(Tenant::class);
```

---

# Authentication Flow

```text
User Login
     │
     ▼
POST /auth/login
     │
     ▼
Verify Password
     │
     ▼
Generate JWT Token
     │
     ▼
Return Access Token
     │
     ▼
Swagger Authorize
     │
     ▼
Protected APIs
```

---

# API Endpoints

## Authentication

| Method | Endpoint |
|----------|----------|
| POST | /auth/login |

---

## Tenants

| Method | Endpoint |
|----------|----------|
| GET | /tenants |
| POST | /tenants |

---

## Users

| Method | Endpoint |
|----------|----------|
| GET | /users |
| POST | /users |
| GET | /users/me |

---

# Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/account-management-python.git

cd account-management-python
```

---

# Windows Setup

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

```bash
venv\Scripts\activate
```

## Install Packages

```bash
pip install -r requirements.txt
```

---

# Ubuntu / Linux Setup

## Create Virtual Environment

```bash
python3 -m venv venv
```

## Activate Environment

```bash
source venv/bin/activate
```

## Install Packages

```bash
pip install -r requirements.txt
```

---

# macOS Setup

## Create Virtual Environment

```bash
python3 -m venv venv
```

## Activate Environment

```bash
source venv/bin/activate
```

## Install Packages

```bash
pip install -r requirements.txt
```

---

# PostgreSQL Setup

```sql
CREATE DATABASE account_management;
```

---

# Environment Configuration

Create `.env`

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/account_management

SECRET_KEY=your_super_secret_key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

# Alembic Commands

## Create Migration

```bash
alembic revision --autogenerate -m "migration name"
```

## Apply Migration

```bash
alembic upgrade head
```

## Current Version

```bash
alembic current
```

## Migration History

```bash
alembic history
```

## Rollback Last Migration

```bash
alembic downgrade -1
```

---

# Run Application

```bash
uvicorn app.main:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

---

# API Documentation

## Swagger UI

```text
http://127.0.0.1:8000/docs
```

## OpenAPI JSON

```text
http://127.0.0.1:8000/openapi.json
```

---

# Swagger Authorization Guide

## Step 1 - Create User

```http
POST /users
```

Example Request:

```json
{
  "tenant_id": 1,
  "name": "Sandeep",
  "email": "sandeep@example.com",
  "phone": "9999999999",
  "password": "123456"
}
```

---

## Step 2 - Login

```http
POST /auth/login
```

Form Data:

```text
username = sandeep@example.com
password = 123456
```

Response:

```json
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer"
}
```

---

## Step 3 - Authorize

Click:

```text
Authorize
```

Paste:

```text
Bearer eyJhbGc...
```

Click:

```text
Authorize
```

---

## Step 4 - Access Protected APIs

```http
GET /users
```

```http
GET /users/me
```

---

# Useful Commands

## Install New Package

```bash
pip install package_name
```

Update requirements:

```bash
pip freeze > requirements.txt
```

---

## Create Migration

```bash
alembic revision --autogenerate -m "migration message"
```

---

## Run Migration

```bash
alembic upgrade head
```

---

## Rollback Migration

```bash
alembic downgrade -1
```

---

## Show Migration History

```bash
alembic history
```

---

## Show Current Migration

```bash
alembic current
```

---

## Start Development Server

```bash
uvicorn app.main:app --reload
```

---

# Important Concepts

## FastAPI

Modern high-performance Python framework for APIs.

Laravel:

```php
Route::get('/users');
```

FastAPI:

```python
@router.get("/users")
```

---

## SQLAlchemy

Python ORM similar to Laravel Eloquent.

Laravel:

```php
User::all();
```

SQLAlchemy:

```python
db.query(User).all()
```

---

## Alembic

Database migration tool.

Laravel:

```bash
php artisan migrate
```

Alembic:

```bash
alembic upgrade head
```

---

## Pydantic

Request validation and serialization.

Laravel:

```php
FormRequest
```

FastAPI:

```python
class UserCreate(BaseModel):
    email: EmailStr
```

---

## JWT Authentication

JWT stores user identity inside a signed token.

Structure:

```text
Header
Payload
Signature
```

Used for:

- Login Authentication
- API Security
- Mobile Applications
- Single Page Applications (SPA)

---

# Learning Roadmap

## Phase 1 ✅

- Project Setup
- PostgreSQL
- SQLAlchemy
- Alembic
- Models
- Relationships

## Phase 2 ✅

- CRUD APIs
- Schemas
- Swagger Documentation

## Phase 3 ✅

- Password Hashing
- JWT Authentication
- Protected Routes
- Current User Endpoint

## Phase 4 🚀

- Categories Module
- Accounts Module
- Transactions Module

## Phase 5

- Dashboard
- Reports
- Analytics

## Phase 6

- Docker
- CI/CD
- AWS Deployment

---

# Target Audience

- Personal Finance Users
- Freelancers
- Startups
- Small Businesses
- Organizations
- Python Learners
- FastAPI Developers

---

# Future SaaS Modules

- Categories
- Accounts
- Transactions
- Expense Tracking
- Income Tracking
- Cash Flow Reports
- Dashboard Analytics
- File Attachments
- Email Notifications
- Subscription Plans
- Audit Logs
- Mobile App API

---

# Author

## Sandeep Thakkar

Senior Full Stack Developer

13+ Years Experience

### Skills

- Laravel
- FastAPI
- React
- Node.js
- PostgreSQL
- AWS
- AI Automation
- n8n
- Zapier
- Claude AI
- MCP

---

# License

MIT License

Copyright (c) 2026 Sandeep Thakkar