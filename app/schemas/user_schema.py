from pydantic import BaseModel, EmailStr, Field, field_validator
import re
from typing import Literal


class UserCreate(BaseModel):
    username: str = Field(
        ...,
        min_length=3,
        max_length=20,
        description="Username must be 3-20 characters"
    ) 

    email: EmailStr

    password: str = Field(
        ...,
        min_length=8,
        max_length=32,
        description="Password must be 8-32 characters"
    )

    role: Literal["admin","user"]

    # Username validation (only letters, numbers, underscore)
    @field_validator("username")
    @classmethod
    def validate_username(cls, value):
        if not re.match(r"^[a-zA-Z0-9_]+$", value):
            raise ValueError(
                "Username can only contain letters, numbers, and underscores"
            )
        return value

    # Strong password validation
    @field_validator("password")
    @classmethod
    def validate_password(cls, value):

        if not re.search(r"[A-Z]", value):
            raise ValueError("Password must contain at least one uppercase letter")

        if not re.search(r"[a-z]", value):
            raise ValueError("Password must contain at least one lowercase letter")

        if not re.search(r"[0-9]", value):
            raise ValueError("Password must contain at least one number")

        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", value):
            raise ValueError("Password must contain at least one special character")

        return value


class UserLogin(BaseModel):
    username: str = Field(
        ...,
        min_length=3,
        max_length=20
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=32
    )


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True
