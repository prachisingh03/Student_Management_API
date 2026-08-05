from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.student import StudentCreate, StudentResponse
from app.services import student_service

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# GET ALL STUDENTS
@router.get("/", response_model=List[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return student_service.list_students(db)

# SEARCH STUDENTS
@router.get("/search", response_model=List[StudentResponse])
def search_students(
    name: str,
    db: Session = Depends(get_db)
):
    return student_service.search_students(db, name)

# FILTER STUDENTS BY COURSE
@router.get("/filter", response_model=List[StudentResponse])
def filter_students(
    course: str,
    db: Session = Depends(get_db)
):
    return student_service.filter_students_by_course(
        db,
        course
    )

# GET STUDENT BY ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    return student_service.get_student_by_id(db, student_id)


# CREATE STUDENT
@router.post("/", response_model=StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    return student_service.create_student(db, student)


# UPDATE STUDENT
@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    updated_student: StudentCreate,
    db: Session = Depends(get_db)
):
    return student_service.update_student(
        db,
        student_id,
        updated_student
    )


# DELETE STUDENT
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return student_service.delete_student(
        db,
        student_id
    )