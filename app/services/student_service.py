from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc

from app.models.student import Student

def list_students(db: Session):

    students = db.query(Student).all()

    return students

def get_student_by_id(db: Session, student_id: int):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student

def create_student(db: Session, student):

    existing_student = db.query(Student).filter(
        Student.email == student.email
    ).first()

    if existing_student:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_student = Student(
        name=student.name,
        email=student.email,
        age=student.age,
        course=student.course,
        phone=student.phone
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student

def update_student(db: Session, student_id: int, student):

    existing_student = get_student_by_id(db, student_id)

    duplicate_email = db.query(Student).filter(
        Student.email == student.email,
        Student.id != student_id
    ).first()

    if duplicate_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    existing_student.name = student.name
    existing_student.email = student.email
    existing_student.age = student.age
    existing_student.course = student.course
    existing_student.phone = student.phone

    db.commit()
    db.refresh(existing_student)

    return existing_student

def delete_student(db: Session, student_id: int):

    student = get_student_by_id(db, student_id)

    db.delete(student)
    db.commit()

    return {
        "message": "Student deleted successfully"
    }

def filter_students_by_course(db: Session, course: str):

    students = db.query(Student).filter(
        Student.course.ilike(f"%{course}%")
    ).all()

    return students

def search_students(db: Session, name: str):

    students = db.query(Student).filter(
        Student.name.ilike(f"%{name}%")
    ).all()

    return students

def get_students_with_pagination(
    db: Session,
    page: int,
    limit: int
):

    offset = (page - 1) * limit

    total_students = db.query(Student).count()

    students = (
        db.query(Student)
        .offset(offset)
        .limit(limit)
        .all()
    )

    total_pages = (total_students + limit - 1) // limit

    return {
        "page": page,
        "limit": limit,
        "total_students": total_students,
        "total_pages": total_pages,
        "data": students
    }

def sort_students(
    db: Session,
    order: str
):

    if order.lower() == "desc":
        students = db.query(Student).order_by(
            desc(Student.name)
        ).all()

    else:
        students = db.query(Student).order_by(
            asc(Student.name)
        ).all()

    return students