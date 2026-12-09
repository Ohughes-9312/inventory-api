
"""baseline existing inventory schema

Revision ID: d9688982630f
Revises:
Create Date: 2026-11-28

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "d9688982630f"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create the inventory database schema."""

    # 1. Categories
    op.create_table(
        "categories",
        sa.Column("category_id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("category_name", sa.String(length=100), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint("category_id", name="categories_pkey"),
        sa.UniqueConstraint("category_name", name="categories_category_name_key"),
        sa.CheckConstraint(
            "LENGTH(TRIM(category_name)) > 0",
            name="chk_category_name_not_empty",
        ),
    )

    # 2. Suppliers
    op.create_table(
        "suppliers",
        sa.Column("supplier_id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("supplier_name", sa.String(length=150), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=True),
        sa.Column("phone", sa.String(length=30), nullable=True),
        sa.PrimaryKeyConstraint("supplier_id", name="suppliers_pkey"),
        sa.UniqueConstraint("email", name="suppliers_email_key"),
        sa.CheckConstraint(
            "LENGTH(TRIM(supplier_name)) > 0",
            name="chk_supplier_name_not_empty",
        ),
    )

    # 3. Products
    op.create_table(
        "products",
        sa.Column("product_id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("category_id", sa.Integer(), nullable=False),
        sa.Column("supplier_id", sa.Integer(), nullable=True),
        sa.Column("sku", sa.String(length=50), nullable=False),
        sa.Column("product_name", sa.String(length=150), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column(
            "unit_price",
            sa.Numeric(precision=10, scale=2),
            server_default=sa.text("0.00"),
            nullable=False,
        ),
        sa.Column(
            "quantity_in_stock",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),
        sa.Column(
            "reorder_level",
            sa.Integer(),
            server_default=sa.text("10"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["category_id"],
            ["categories.category_id"],
            name="fk_product_category",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["supplier_id"],
            ["suppliers.supplier_id"],
            name="fk_product_supplier",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("product_id", name="products_pkey"),
        sa.UniqueConstraint("sku", name="products_sku_key"),
        sa.CheckConstraint(
            "LENGTH(TRIM(product_name)) > 0",
            name="chk_product_name_not_empty",
        ),
        sa.CheckConstraint(
            "LENGTH(TRIM(sku)) > 0",
            name="chk_product_sku_not_empty",
        ),
        sa.CheckConstraint(
            "unit_price >= 0",
            name="chk_product_price_nonnegative",
        ),
        sa.CheckConstraint(
            "quantity_in_stock >= 0",
            name="chk_product_stock_nonnegative",
        ),
        sa.CheckConstraint(
            "reorder_level >= 0",
            name="chk_product_reorder_nonnegative",
        ),
    )

    # 4. Inventory transactions
    op.create_table(
        "inventory_transactions",
        sa.Column(
            "transaction_id",
            sa.Integer(),
            autoincrement=True,
            nullable=False,
        ),
        sa.Column("product_id", sa.Integer(), nullable=False),
        sa.Column("transaction_type", sa.String(length=20), nullable=False),
        sa.Column("quantity", sa.Integer(), nullable=False),
        sa.Column(
            "transaction_date",
            sa.DateTime(),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.ForeignKeyConstraint(
            ["product_id"],
            ["products.product_id"],
            name="fk_transaction_product",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint(
            "transaction_id",
            name="inventory_transactions_pkey",
        ),
        sa.CheckConstraint(
            "transaction_type IN "
            "('STOCK_IN', 'STOCK_OUT', 'ADJUSTMENT_IN', 'ADJUSTMENT_OUT')",
            name="chk_transaction_type",
        ),
        sa.CheckConstraint(
            "quantity > 0",
            name="chk_transaction_quantity_positive",
        ),
    )


def downgrade() -> None:
    """Remove the inventory database schema."""

    op.drop_table("inventory_transactions")
    op.drop_table("products")
    op.drop_table("suppliers")
    op.drop_table("categories")
