from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.actor.model import Actor
    from app.category.model import Category
    from app.inventory.model import Inventory
    from app.language.model import Language


class Film(Base):
    __tablename__ = "film"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(128), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    release_year: Mapped[int] = mapped_column(Integer, nullable=True)
    language_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("language.id"), nullable=False
    )
    rental_duration: Mapped[int] = mapped_column(Integer, default=3, nullable=False)
    rental_rate: Mapped[float] = mapped_column(
        Numeric(4, 2), default=0.0, nullable=False
    )
    length: Mapped[int] = mapped_column(Integer, nullable=True)
    replacement_cost: Mapped[float] = mapped_column(
        Numeric(5, 2), default=0.0, nullable=False
    )

    language: Mapped[Language] = relationship(back_populates="films")

    actors: Mapped[list[Actor]] = relationship(
        secondary="film_actor", back_populates="films"
    )

    categories: Mapped[list[Category]] = relationship(
        secondary="film_category", back_populates="films"
    )

    inventories: Mapped[list[Inventory]] = relationship(back_populates="film")

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, onupdate=datetime.now
    )

    def __repr__(self) -> str:
        return (
            f"Film(id={self.id}, "
            f"title={self.title!r}, "
            f"description={self.description!r}, ...)"
        )
