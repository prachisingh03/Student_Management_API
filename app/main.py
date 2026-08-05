from fastapi import FastAPI

from app.database.connection import Base, engine
from app.models.student import Student
from app.api.student import router as student_router

app = FastAPI(
    title="Student Management API",
    description="My First FastAPI Project",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)
app.include_router(student_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API"
    }
