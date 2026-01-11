from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    """Schema for creating a new user."""

    name: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="User full name",
        example="John Doe",
    )
    email: EmailStr = Field(
        ...,
        description="User email address (must be unique and valid)",
        example="john@example.com",
    )


class UserResponse(BaseModel):
    """Schema for user response."""

    id: int = Field(..., description="User ID", example=1)
    name: str = Field(..., description="User full name", example="John Doe")
    email: str = Field(..., description="User email", example="john@example.com")


