from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.city.model import City
    from app.customer.model import Customer
    from app.staff.model import Staff
    from app.store.model import Store


class Address(Base):
    __tablename__ = "address"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    address: Mapped[str] = mapped_column(String(50), nullable=False)
    address2: Mapped[str | None] = mapped_column(String(50), nullable=True)
    district: Mapped[str] = mapped_column(String(20), nullable=False)
    postal_code: Mapped[str | None] = mapped_column(String(10), nullable=True)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)

    city_id: Mapped[int] = mapped_column(Integer, ForeignKey("city.id"), nullable=False)

    # relationships
    city: Mapped[City] = relationship(back_populates="addresses")
    customers: Mapped[list[Customer]] = relationship(back_populates="address")
    staffs: Mapped[list[Staff]] = relationship(back_populates="address")
    stores: Mapped[list[Store]] = relationship(back_populates="address")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, onupdate=datetime.now
    )

    def __repr__(self) -> str:
        return (
            f"Address(id={self.id}, "
            f"address={self.address!r}, "
            f"address2={self.address2!r}, "
            f"district={self.district!r}, "
            f"postal_code={self.postal_code!r}, "
            f"phone={self.phone!r}, "
            f"city_id={self.city_id})"
        )
