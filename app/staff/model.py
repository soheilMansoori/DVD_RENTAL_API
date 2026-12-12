from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.address.model import Address
    from app.payment.model import Payment
    from app.rental.model import Rental
    from app.store.model import Store


class Staff(Base):
    __tablename__ = "staff"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(45), nullable=False)
    last_name: Mapped[str] = mapped_column(String(45), nullable=False)
    address_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("address.id"), nullable=False
    )
    email: Mapped[str] = mapped_column(String(50), nullable=True)
    store_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("store.id", use_alter=True, name="fk_staff_store_id"),
        nullable=False,
    )
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    username: Mapped[str] = mapped_column(String(16), nullable=False)
    password: Mapped[str] = mapped_column(String(40), nullable=True)

    address: Mapped[Address] = relationship(back_populates="staffs")

    store: Mapped[Store] = relationship(
        back_populates="staffs", foreign_keys="Staff.store_id"
    )

    managed_store: Mapped[Store | None] = relationship(
        back_populates="manager", foreign_keys="Store.manager_staff_id", uselist=False
    )

    rentals: Mapped[list[Rental]] = relationship(back_populates="staff")
    payments: Mapped[list[Payment]] = relationship(back_populates="staff")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, onupdate=datetime.now
    )

    def __repr__(self) -> str:
        return (
            f"Staff(id={self.id}, "
            f"first_name={self.first_name!r}, "
            f"last_name={self.last_name!r}, "
            f"email={self.email!r}, "
            f"username={self.username!r}, "
            f"store_id={self.store_id}, "
            f"address_id={self.address_id}, "
            f"active={self.active})"
        )
