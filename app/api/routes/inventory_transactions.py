
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models import Product, InventoryTransaction
from app.schemas import (
    InventoryTransactionCreate,
    InventoryTransactionResponse,
)


router = APIRouter(
    prefix="/transactions",
    tags=["inventory transactions"],
)


@router.post(
    "/",
    response_model=InventoryTransactionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_transaction(
    transaction_data: InventoryTransactionCreate,
    db: Session = Depends(get_db),
):
    # Lock the product row while processing the stock change.
    statement = (
        select(Product)
        .where(Product.product_id == transaction_data.product_id)
        .with_for_update()
    )

    product = db.scalar(statement)

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found.",
        )

    transaction_type = transaction_data.transaction_type
    quantity = transaction_data.quantity

    # Determine whether stock should increase or decrease.
    if transaction_type in ("STOCK_IN", "ADJUSTMENT_IN"):
        product.quantity_in_stock += quantity

    elif transaction_type in ("STOCK_OUT", "ADJUSTMENT_OUT"):
        if product.quantity_in_stock < quantity:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Insufficient stock for this transaction.",
            )

        product.quantity_in_stock -= quantity

    transaction = InventoryTransaction(
        **transaction_data.model_dump()
    )

    db.add(transaction)

    try:
        # Save the stock change and transaction together.
        db.commit()
        db.refresh(transaction)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="The inventory transaction violated a database constraint.",
        )

    return transaction


@router.get(
    "/",
    response_model=list[InventoryTransactionResponse],
)
def get_transactions(
    db: Session = Depends(get_db),
):
    statement = (
        select(InventoryTransaction)
        .order_by(
            InventoryTransaction.transaction_date.desc(),
            InventoryTransaction.transaction_id.desc(),
        )
    )

    transactions = db.scalars(statement).all()

    return transactions


@router.get(
    "/{transaction_id}",
    response_model=InventoryTransactionResponse,
)
def get_transaction(
    transaction_id: int,
    db: Session = Depends(get_db),
):
    transaction = db.get(InventoryTransaction, transaction_id)

    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inventory transaction not found.",
        )

    return transaction
