from pydantic import BaseModel, Field, field_validator
from typing import Optional
import re



class ProductCreate(BaseModel):
    name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Product name must be between 3 and 100 characters"
    )

    description: str = Field(
        ...,
        min_length=5,
        max_length=500,
        description="Description must be between 5 and 500 characters"
    )

    price: float = Field(
        ...,
        gt=0,
        description="Price must be greater than 0"
    )

    quantity: int = Field(
        ...,
        ge=0,
        description="Quantity cannot be negative"
    )


    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not re.match(r"^[a-zA-Z0-9\s\-]+$", value):
            raise ValueError(
                "Product name can only contain letters, numbers, spaces, and hyphens"
            )
        return value.strip()

    @field_validator("description")
    @classmethod
    def validate_description(cls, value):
        return value.strip()

    @field_validator("price")
    @classmethod
    def validate_price_precision(cls, value):
        if round(value, 2) != value:
            raise ValueError("Price can have maximum 2 decimal places")
        return value


class ProductResponse(ProductCreate):
    id: int

    class Config:
        from_attributes = True


from pydantic import BaseModel, Field
from typing import Optional
from decimal import Decimal


class ProductUpdate(BaseModel):

    name: Optional[str] = Field(
        None,
        min_length=3,
        max_length=100,
        description="Product name must be between 3 and 100 characters"
    )

    description: Optional[str] = Field(
        None,
        min_length=5,
        max_length=500
    )

    price: Optional[Decimal] = Field(
        None,
        gt=0,
        description="Price must be greater than 0"
    )

    quantity: Optional[int] = Field(
        None,
        ge=0,
        description="Quantity cannot be negative"
    )
