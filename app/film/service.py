from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.actor.model import Actor
from app.category.model import Category
from app.core.dependencies import Pagination, get_db
from app.core.schemas import PaginatedResponseSchema
from app.film_actor.model import FilmActor
from app.film_category.model import FilmCategory
from app.inventory.model import Inventory

from .model import Film
from .schema import (
    CreateFilmSchema,
    FilmFiltersSchema,
    PatchFilmSchema,
    UpdateFilmSchema,
)


class FilmService:
    def __init__(self, db: Annotated[Session, Depends(get_db)]) -> None:
        self.db: Session = db
        self.model = Film

    def get_all(
        self, pagination: Pagination, filters: FilmFiltersSchema
    ) -> PaginatedResponseSchema[Film]:
        query = self.db.query(self.model)

        if filters.title:
            query = query.filter(self.model.title.ilike(f"%{filters.title}%"))

        if filters.language_id:
            query = query.filter(self.model.language_id == filters.language_id)

        if filters.release_year:
            query = query.filter(self.model.release_year == filters.release_year)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = (
            query.order_by(self.model.title).offset(offset).limit(pagination.size).all()
        )

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )

    def get_by_id(self, film_id: int) -> Film | None:
        return (
            self.db.query(self.model)
            .options(joinedload(self.model.language))
            .filter_by(id=film_id)
            .one_or_none()
        )

    def create(self, data: CreateFilmSchema) -> Film:
        new_film = self.model(**data.model_dump())
        self.db.add(new_film)
        self.db.commit()
        self.db.refresh(new_film)
        return new_film

    def update(self, film_id: int, data: UpdateFilmSchema) -> Film | None:
        film = self.get_by_id(film_id)
        if not film:
            return None

        update_data = data.model_dump()
        for key, value in update_data.items():
            setattr(film, key, value)

        self.db.commit()
        self.db.refresh(film)
        return film

    def patch(self, film_id: int, data: PatchFilmSchema) -> Film | None:
        film = self.get_by_id(film_id)
        if not film:
            return None

        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(film, key, value)

        self.db.commit()
        self.db.refresh(film)
        return film

    def delete(self, film_id: int) -> Film | None:
        film = self.get_by_id(film_id)
        if not film:
            return None

        if self.db.query(Inventory).filter(Inventory.film_id == film_id).count() > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="cannot delete film that has inventory",
            )

        if self.db.query(FilmActor).filter(FilmActor.film_id == film_id).count() > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="cannot delete film that has actors assigned",
            )

        if (
            self.db.query(FilmCategory).filter(FilmCategory.film_id == film_id).count()
            > 0
        ):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="cannot delete film that has categories assigned",
            )

        self.db.delete(film)
        self.db.commit()
        return film

    def get_actors_by_film(
        self, film_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[Actor]:
        query = (
            self.db.query(Actor)
            .join(FilmActor, FilmActor.actor_id == Actor.id)
            .filter(FilmActor.film_id == film_id)
        )

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = (
            query.order_by(Actor.last_name, Actor.first_name)
            .offset(offset)
            .limit(pagination.size)
            .all()
        )

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )

    def get_categories_by_film(
        self, film_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[Category]:
        query = (
            self.db.query(Category)
            .join(FilmCategory, FilmCategory.category_id == Category.id)
            .filter(FilmCategory.film_id == film_id)
        )

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = (
            query.order_by(Category.name).offset(offset).limit(pagination.size).all()
        )

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )

    def get_inventories_by_film(
        self, film_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[Inventory]:
        query = self.db.query(Inventory).filter(Inventory.film_id == film_id)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = query.order_by(Inventory.id).offset(offset).limit(pagination.size).all()

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )
