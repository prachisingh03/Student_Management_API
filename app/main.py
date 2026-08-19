from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api.auth import router as auth_router
from app.api.student import router as student_router
from app.database.connection import Base, engine
from app.models.student import Student
from app.models.user import User


app = FastAPI(
    title="Student Management API",
    description="""
    A REST API built using FastAPI.

    ## Features

    - User Registration
    - User Login (JWT Authentication)
    - Get Current User
    - Student CRUD Operations
    - Search Students
    - Filter Students
    - Sort Students
    - Pagination
    - Input Validation
    - Error Handling
    - Protected Routes using JWT
    """,
    version="1.0.0"
)

# Exception Handlers

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "message": "Validation Error",
            "errors": exc.errors()
        }
    )


@app.exception_handler(404)
async def not_found(request: Request, exc):
    return JSONResponse(
        status_code=404,
        content={
            "message": "Resource Not Found"
        }
    )


# Database Setup

# Create database tables if they do not already exist.
Base.metadata.create_all(bind=engine)


# API Routers

# Register authentication and student API routes.
app.include_router(auth_router)
app.include_router(student_router)


# Home Route

@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Student Management API",
        "status": "Running Successfully",
        "docs": "/docs"
    }