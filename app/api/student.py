from typing import List

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.database.connection import get_db
from app.models.user import User
from app.schemas.student import (
    PaginationResponse,
    StudentCreate,
    StudentResponse
)
from app.services import student_service


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# Get all students
@router.get("/", response_model=List[StudentResponse])
def get_students(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return student_service.list_students(db)


# Search students by name
@router.get("/search", response_model=List[StudentResponse])
def search_students(
    name: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return student_service.search_students(db, name)


# Filter students by course
@router.get("/filter", response_model=List[StudentResponse])
def filter_students(
    course: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return student_service.filter_students_by_course(
        db,
        course
    )


# Get students with pagination
@router.get("/page", response_model=PaginationResponse)
def get_students_page(
    page: int = Query(1, ge=1),
    limit: int = Query(2, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return student_service.get_students_with_pagination(
        db,
        page,
        limit
    )


# Sort students
@router.get("/sort", response_model=List[StudentResponse])
def sort_students(
    order: str = "asc",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return student_service.sort_students(
        db,
        order
    )


# Get student by ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return student_service.get_student_by_id(
        db,
        student_id
    )


# Create a new student
@router.post("/", response_model=StudentResponse)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return student_service.create_student(
        db,
        student
    )


# Update student details
@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    updated_student: StudentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return student_service.update_student(
        db,
        student_id,
        updated_student
    )


# Delete a student
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return student_service.delete_student(
        db,
        student_id
    )