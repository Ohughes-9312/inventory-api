
from decimal import Decimal

from sqlalchemy import (
    String,
    Text,
    Numeric,
    Integer,
    ForeignKey,
    CheckConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Product(Base):
    __tablename__ = "products"

    product_id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.category_id", ondelete="RESTRICT"),
        nullable=False,
    )

    supplier_id: Mapped[int | None] = mapped_column(
        ForeignKey("suppliers.supplier_id", ondelete="RESTRICT"),
        nullable=True,
    )

    sku: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        unique=True,
    )

    product_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
        default=0.00,
    )

    quantity_in_stock: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    reorder_level: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=10,
    )

    __table_args__ = (
        CheckConstraint(
            "LENGTH(TRIM(product_name)) > 0",
            name="chk_product_name_not_empty",
        ),
        CheckConstraint(
            "LENGTH(TRIM(sku)) > 0",
            name="chk_product_sku_not_empty",
        ),
        CheckConstraint(
            "unit_price >= 0",
            name="chk_product_price_nonnegative",
        ),
        CheckConstraint(
            "quantity_in_stock >= 0",
            name="chk_product_stock_nonnegative",
        ),
        CheckConstraint(
            "reorder_level >= 0",
            name="chk_product_reorder_nonnegative",
        ),
    )

    category = relationship(
        "Category",
        back_populates="products",
    )

    supplier = relationship(
        "Supplier",
        back_populates="products",
    )

    transactions = relationship(
        "InventoryTransaction",
        back_populates="product",
    )

    def __repr__(self):
        return (
            f"<Product(product_id={self.product_id}, "
            f"sku='{self.sku}', name='{self.product_name}')>"
        )
