
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


TransactionType = Literal[
    "STOCK_IN",
    "STOCK_OUT",
    "ADJUSTMENT_IN",
    "ADJUSTMENT_OUT",
]


class InventoryTransactionCreate(BaseModel):
    product_id: int = Field(gt=0)
    transaction_type: TransactionType
    quantity: int = Field(gt=0)
    notes: str | None = None


class InventoryTransactionResponse(BaseModel):
    transaction_id: int
    product_id: int
    transaction_type: TransactionType
    quantity: int
    transaction_date: datetime
    notes: str | None = None

    model_config = ConfigDict(from_attributes=True)
