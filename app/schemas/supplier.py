
from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
)


class SupplierCreate(BaseModel):
    supplier_name: str = Field(
        min_length=1,
        max_length=150,
    )
    email: EmailStr | None = None
    phone: str | None = Field(
        default=None,
        max_length=30,
    )

    @field_validator("supplier_name")
    @classmethod
    def validate_supplier_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Supplier name cannot be empty or whitespace")

        return value

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str | None) -> str | None:
        if value is not None:
            value = value.strip()

            if not value:
                raise ValueError("Phone cannot be empty or whitespace")

        return value


class SupplierUpdate(BaseModel):
    supplier_name: str | None = Field(
        default=None,
        min_length=1,
        max_length=150,
    )
    email: EmailStr | None = None
    phone: str | None = Field(
        default=None,
        max_length=30,
    )

    @field_validator("supplier_name")
    @classmethod
    def validate_supplier_name(cls, value: str | None) -> str:
        if value is None:
            raise ValueError("Supplier name cannot be null")

        value = value.strip()

        if not value:
            raise ValueError("Supplier name cannot be empty or whitespace")

        return value

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str | None) -> str | None:
        if value is not None:
            value = value.strip()

            if not value:
                raise ValueError("Phone cannot be empty or whitespace")

        return value


class SupplierResponse(BaseModel):
    supplier_id: int
    supplier_name: str
    email: EmailStr | None = None
    phone: str | None = None

    model_config = ConfigDict(from_attributes=True)
