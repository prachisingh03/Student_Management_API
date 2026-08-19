from pydantic import BaseModel, EmailStr, Field


# Register Schema
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    email: EmailStr
    password: str = Field(min_length=6)


# Login Schema
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Register Response Schema
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True


# JWT Token Response Schema
class Token(BaseModel):
    access_token: str
    token_type: str