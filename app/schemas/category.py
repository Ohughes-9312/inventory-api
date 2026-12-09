
from pydantic import BaseModel, ConfigDict, Field, field_validator


class CategoryCreate(BaseModel):
    category_name: str = Field(
        min_length=1,
        max_length=100,
    )
    description: str | None = None

    @field_validator("category_name")
    @classmethod
    def validate_category_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Category name cannot be empty or whitespace")

        return value


class CategoryUpdate(BaseModel):
    category_name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )
    description: str | None = None

    @field_validator("category_name")
    @classmethod
    def validate_category_name(cls, value: str | None) -> str:
        if value is None:
            raise ValueError("Category name cannot be null")

        value = value.strip()

        if not value:
            raise ValueError("Category name cannot be empty or whitespace")

        return value


class CategoryResponse(BaseModel):
    category_id: int
    category_name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)
