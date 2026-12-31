
from pydantic import BaseModel, EmailStr, Field


# Student Schema

class StudentCreate(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(gt=0, le=100)
    email: EmailStr


# User Registration Schema
class UserCreate(BaseModel):
    email: EmailStr
    password: str


# User Response Schema
class UserResponse(BaseModel):
    id: int
    email: EmailStr

    class Config:
        from_attributes = True


# JWT Token Schema
class Token(BaseModel):
    access_token: str
    token_type: str

