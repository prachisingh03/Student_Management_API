from pydantic import BaseModel, EmailStr


class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    age: int
    course: str
    phone: str


class StudentResponse(StudentCreate):
    id: int

    class Config:
        from_attributes = True
