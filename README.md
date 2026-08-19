# Student Management API

A REST API built using FastAPI for managing student records with JWT-based authentication.

## Features

- User Registration
- User Login
- JWT Authentication
- Get Current User
- Protected Routes
- Student CRUD Operations
- Search Students
- Filter Students
- Sort Students
- Pagination
- Input Validation
- Error Handling
- SQLite Database
- Swagger API Documentation

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT
- Uvicorn
- Passlib

## Project Structure

```text
Student_Management_API/
│
├── app/
│   ├── api/
│   │   ├── auth.py
│   │   └── student.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── security.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   └── base.py
│   │
│   ├── models/
│   │   ├── student.py
│   │   └── user.py
│   │
│   ├── schemas/
│   │   ├── student.py
│   │   └── user.py
│   │
│   ├── services/
│   │   ├── auth_service.py
│   │   └── student_service.py
│   │
│   └── main.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/prachisingh03/Student_Management_API.git
cd Student_Management_API
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Authentication

The API uses JWT-based authentication.

1. Register a user using `/auth/register`
2. Login using `/auth/login`
3. Click the **Authorize** button in Swagger
4. Enter your login credentials
5. Access the protected student routes

## Main API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and generate JWT token |
| GET | `/auth/me` | Get current authenticated user |

### Students

| Method | Endpoint | Description |
|---|---|---|
| GET | `/students/` | Get all students |
| POST | `/students/` | Create a student |
| GET | `/students/{student_id}` | Get student by ID |
| PUT | `/students/{student_id}` | Update student |
| DELETE | `/students/{student_id}` | Delete student |
| GET | `/students/search` | Search students |
| GET | `/students/filter` | Filter students by course |
| GET | `/students/sort` | Sort students |
| GET | `/students/page` | Get paginated students |

## Database

The project uses **SQLite** as the database and **SQLAlchemy** as the ORM.

## Author

**Prachi Singh**

B.Tech –CSE (Artificial Intelligence & Machine Learning)