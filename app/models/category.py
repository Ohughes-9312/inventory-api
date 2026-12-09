from sqlalchemy import String, Text, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Category(Base):
    __tablename__="categories"

    category_id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    category_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True,
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=True,
    )

    __table_args__ = (
        CheckConstraint(
            "LENGTH(TRIM(category_name)) > 0",
            name="chk_category_name_not_empty",
        ),
    )

    products = relationship(
        "Product",
        back_populates="category",
    )

    def __repr__(self):
        return f"<Category(category_id={self.category_id}, name='{self.category_name}')>"