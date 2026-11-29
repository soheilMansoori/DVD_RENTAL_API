from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import Pagination, get_db
from app.core.schemas import PaginatedResponseSchema
from app.film.model import Film

from .model import Language
from .schema import CreateLanguageSchema, LanguageFiltersSchema


class LanguageService:
    def __init__(self, db: Annotated[Session, Depends(get_db)]) -> None:
        self.db: Session = db
        self.model = Language

    def get_all(
        self, pagination: Pagination, filters: LanguageFiltersSchema
    ) -> PaginatedResponseSchema[Language]:
        query = self.db.query(self.model)

        if filters.name:
            query = query.filter(self.model.name.ilike(f"%{filters.name}%"))

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = (
            query.order_by(self.model.name).offset(offset).limit(pagination.size).all()
        )

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )

    def get_by_id(self, language_id: int) -> Language | None:
        return self.db.query(self.model).filter_by(id=language_id).one_or_none()

    def create(self, data: CreateLanguageSchema) -> Language:
        exists = self.db.query(self.model).filter(self.model.name == data.name).first()
        if exists:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Language already exists",
            )

        new_language = self.model(**data.model_dump())
        self.db.add(new_language)
        self.db.commit()
        self.db.refresh(new_language)
        return new_language

    def delete(self, language_id: int) -> Language | None:
        language = self.get_by_id(language_id)
        if not language:
            return None

        if self.db.query(Film).filter(Film.language_id == language_id).count() > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Cannot delete language that is used by films",
            )

        self.db.delete(language)
        self.db.commit()
        return language

    def get_films_by_language(
        self, language_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[Film]:
        query = self.db.query(Film).filter(Film.language_id == language_id)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = query.order_by(Film.title).offset(offset).limit(pagination.size).all()

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )
