# PP2 – Backend API

A RESTful backend API built with **FastAPI** and **PostgreSQL**, featuring user authentication, JWT-based authorization, and task management.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT (JSON Web Tokens)
- Argon2 password hashing

## Features

- User registration and login
- Secure password hashing
- JWT authentication and authorization
- User profile retrieval
- Task creation, retrieval, updating, and deletion
- User-specific task access
- Environment-based configuration
- Application logging

## Project Structure

```text
app/
├── core/        # Security, tokens, dependencies, logging
├── database/    # Database connection and sessions
├── models/      # SQLAlchemy models
├── routers/     # API endpoints
├── schemas/     # Request and response validation
├── services/    # Business logic
├── config.py    # Application settings
└── main.py      # FastAPI application

test/            # Tests
.env.example     # Environment variable template
requirements.txt # Python dependencies
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shahriarhameem22/Backend-api.git
cd Backend-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure your PostgreSQL credentials and JWT settings.

**Never commit your `.env` file or expose your secret keys.**

### 5. Run the application

```bash
python -m uvicorn app.main:app --reload
```

The backend will run at:

`http://127.0.0.1:8000`

## API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Authentication

The API uses JWT Bearer authentication to protect authorized endpoints.

Users must log in to obtain an access token and provide it when accessing protected routes.

## License

This project is currently developed for educational and portfolio purposes.
