from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.film.model import Film
    from app.rental.model import Rental
    from app.store.model import Store


class Inventory(Base):
    __tablename__ = "inventory"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    film_id: Mapped[int] = mapped_column(Integer, ForeignKey("film.id"), nullable=False)
    store_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("store.id"), nullable=False
    )

    film: Mapped[Film] = relationship(back_populates="inventories")
    store: Mapped[Store] = relationship(back_populates="inventories")
    rentals: Mapped[list[Rental]] = relationship(back_populates="inventory")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, onupdate=datetime.now
    )

    def __repr__(self) -> str:
        return (
            f"Inventory(id={self.id}, film_id={self.film_id}, store_id={self.store_id})"
        )
