from sqlalchemy import String, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Supplier(Base):
    __tablename__ = "suppliers"

    supplier_id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    supplier_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    email: Mapped[str | None] = mapped_column(
        String(255),
        unique=True,
        nullable=True,
    )

    phone: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    __table_args__ = (
        CheckConstraint(
            "LENGTH(TRIM(supplier_name)) > 0",
            name="chk_supplier_name_not_empty",
        ),
    )

    products = relationship(
        "Product",
        back_populates="supplier",
    )

    def __repr__(self):
        return (
            f"<Supplier(supplier_id={self.supplier_id}, "
            f"name='{self.supplier_name}')>"
        )