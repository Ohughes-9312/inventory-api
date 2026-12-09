
from decimal import Decimal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)


class ProductCreate(BaseModel):
    category_id: int = Field(gt=0)
    supplier_id: int | None = Field(default=None, gt=0)

    sku: str = Field(min_length=1, max_length=50)
    product_name: str = Field(min_length=1, max_length=150)
    description: str | None = None

    unit_price: Decimal = Field(
        default=Decimal("0.00"),
        ge=0,
        max_digits=10,
        decimal_places=2,
    )

    quantity_in_stock: int = Field(default=0, ge=0)
    reorder_level: int = Field(default=10, ge=0)

    @field_validator("sku", "product_name")
    @classmethod
    def validate_required_text(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Field cannot be empty or whitespace")

        return value


class ProductUpdate(BaseModel):
    category_id: int | None = Field(default=None, gt=0)
    supplier_id: int | None = Field(default=None, gt=0)

    sku: str | None = Field(default=None, min_length=1, max_length=50)
    product_name: str | None = Field(
        default=None,
        min_length=1,
        max_length=150,
    )
    description: str | None = None

    unit_price: Decimal | None = Field(
        default=None,
        ge=0,
        max_digits=10,
        decimal_places=2,
    )

    quantity_in_stock: int | None = Field(default=None, ge=0)
    reorder_level: int | None = Field(default=None, ge=0)

    
    @field_validator(
        "category_id",
        "sku",
        "product_name",
        "unit_price",
        "quantity_in_stock",
        "reorder_level",
    )
    @classmethod
    def validate_required_fields(cls, value):
        if value is None:
            raise ValueError("This field cannot be null")

        if isinstance(value, str):
            value = value.strip()

            if not value:
                raise ValueError("Field cannot be empty or whitespace")

        return value



class ProductResponse(BaseModel):
    product_id: int
    category_id: int
    supplier_id: int | None = None

    sku: str
    product_name: str
    description: str | None = None

    unit_price: Decimal
    quantity_in_stock: int
    reorder_level: int

    model_config = ConfigDict(from_attributes=True)
