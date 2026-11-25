from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.customer.model import Customer
    from app.inventory.model import Inventory
    from app.payment.model import Payment
    from app.staff.model import Staff


class Rental(Base):
    __tablename__ = "rental"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    rental_date: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, nullable=False
    )
    return_date: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    inventory_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("inventory.id"), nullable=False
    )
    customer_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("customer.id"), nullable=False
    )
    staff_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("staff.id"), nullable=False
    )

    inventory: Mapped[Inventory] = relationship(back_populates="rentals")
    customer: Mapped[Customer] = relationship(back_populates="rentals")
    staff: Mapped[Staff] = relationship(back_populates="rentals")
    payments: Mapped[list[Payment]] = relationship(back_populates="rental")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, onupdate=datetime.now
    )

    def __repr__(self) -> str:
        return f"Rental(id={self.id}, rental_date={self.rental_date} inventory_id={self.inventory_id} customer_id={self.customer_id} return_date={self.return_date} staff_id={self.staff_id})"
