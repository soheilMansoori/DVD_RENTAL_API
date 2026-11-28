from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.address.model import Address
from app.core.dependencies import Pagination, get_db
from app.core.schemas import PaginatedResponseSchema

from .model import City
from .schema import CityFiltersSchema, CreateCitySchema


class CityService:
    def __init__(self, db: Annotated[Session, Depends(get_db)]) -> None:
        self.db: Session = db
        self.model = City

    def get_all(
        self, pagination: Pagination, filters: CityFiltersSchema
    ) -> PaginatedResponseSchema[City]:
        query = self.db.query(self.model)

        if filters.city:
            query = query.filter(self.model.city.ilike(f"%{filters.city}%"))

        if filters.country_id:
            query = query.filter(self.model.country_id == filters.country_id)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = (
            query.order_by(self.model.city).offset(offset).limit(pagination.size).all()
        )

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )

    def get_by_id(self, city_id: int) -> City | None:
        return (
            self.db.query(self.model)
            .options(joinedload(self.model.country))
            .filter_by(id=city_id)
            .one_or_none()
        )

    def create(self, data: CreateCitySchema) -> City:
        exists = (
            self.db.query(self.model)
            .filter(
                self.model.city == data.city,
                self.model.country_id == data.country_id,
            )
            .first()
        )
        if exists:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="city already exists in this country",
            )

        new_city = self.model(**data.model_dump())
        self.db.add(new_city)
        self.db.commit()
        self.db.refresh(new_city)
        return new_city

    def delete(self, city_id: int) -> City | None:
        city = self.get_by_id(city_id)
        if not city:
            return None

        address_count = (
            self.db.query(Address).filter(Address.city_id == city_id).count()
        )

        if address_count > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="cannot delete city that has addresses",
            )

        self.db.delete(city)
        self.db.commit()
        return city

    def get_addresses_by_city(
        self, city_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[Address]:
        query = self.db.query(Address).filter(Address.city_id == city_id)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = query.order_by(Address.id).offset(offset).limit(pagination.size).all()

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )
