from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.address.model import Address
    from app.customer.model import Customer
    from app.inventory.model import Inventory
    from app.staff.model import Staff


class Store(Base):
    __tablename__ = "store"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    manager_staff_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey("staff.id", use_alter=True, name="fk_store_manager_staff_id"),
        nullable=True,
    )

    address_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("address.id"), nullable=False
    )

    manager: Mapped[Staff | None] = relationship(
        back_populates="managed_store",
        foreign_keys="Store.manager_staff_id",
        uselist=False,
    )

    address: Mapped[Address] = relationship(back_populates="stores")
    staffs: Mapped[list[Staff]] = relationship(
        back_populates="store", foreign_keys="Staff.store_id"
    )
    customers: Mapped[list[Customer]] = relationship(back_populates="store")
    inventories: Mapped[list[Inventory]] = relationship(back_populates="store")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, onupdate=datetime.now
    )

    def __repr__(self) -> str:
        return (
            f"Store(id={self.id}, "
            f"manager_staff_id={self.manager_staff_id}, "
            f"address_id={self.address_id})"
        )
