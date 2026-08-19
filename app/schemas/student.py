from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    name: str = Field(
        min_length=3,
        max_length=50
    )

    email: EmailStr

    age: int = Field(
        ge=18,
        le=100
    )

    course: str = Field(
        min_length=2,
        max_length=50
    )

    phone: str = Field(
        min_length=10,
        max_length=10,
        pattern=r"^[0-9]{10}$"
    )


class StudentResponse(StudentCreate):
    id: int

    class Config:
        from_attributes = True


class PaginationResponse(BaseModel):
    page: int
    limit: int
    total_students: int
    total_pages: int
    data: list[StudentResponse]