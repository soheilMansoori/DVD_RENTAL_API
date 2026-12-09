from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.customer.model import Customer
    from app.rental.model import Rental
    from app.staff.model import Staff


class Payment(Base):
    __tablename__ = "payment"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    customer_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("customer.id"), nullable=False
    )
    staff_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("staff.id"), nullable=False
    )
    rental_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("rental.id"), nullable=False
    )

    amount: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)

    payment_date: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, nullable=False
    )

    customer: Mapped[Customer] = relationship(back_populates="payments")
    staff: Mapped[Staff] = relationship(back_populates="payments")
    rental: Mapped[Rental] = relationship(back_populates="payments")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, onupdate=datetime.now
    )

    def __repr__(self) -> str:
        return (
            f"Payment(id={self.id}, "
            f"amount={self.amount}, "
            f"customer_id={self.customer_id})"
        )
