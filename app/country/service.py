from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.city.model import City
from app.core.dependencies import Pagination, get_db
from app.core.schemas import PaginatedResponseSchema

from .model import Country
from .schema import CountryFiltersSchema, CreateCountrySchema


class CountryService:
    def __init__(self, db: Annotated[Session, Depends(get_db)]) -> None:
        self.db: Session = db
        self.model = Country

    def get_all(
        self, pagination: Pagination, filters: CountryFiltersSchema
    ) -> PaginatedResponseSchema[Country]:
        query = self.db.query(self.model)

        if filters.country:
            query = query.filter(self.model.country.ilike(f"%{filters.country}%"))

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = (
            query.order_by(self.model.country)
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

    def get_by_id(self, country_id: int) -> Country | None:
        return self.db.query(self.model).filter_by(id=country_id).one_or_none()

    def create(self, data: CreateCountrySchema) -> Country:
        exists = (
            self.db.query(self.model).filter(self.model.country == data.country).first()
        )
        if exists:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="country already exists",
            )

        new_country = self.model(**data.model_dump())
        self.db.add(new_country)
        self.db.commit()
        self.db.refresh(new_country)
        return new_country

    def delete(self, country_id: int) -> Country | None:
        country = self.get_by_id(country_id)
        if not country:
            return None

        city_count = self.db.query(City).filter(City.country_id == country_id).count()
        if city_count > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="cannot delete country that has cities",
            )

        self.db.delete(country)
        self.db.commit()

        return country

    def get_cities_by_country(
        self, country_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[City]:
        query = self.db.query(City).filter(City.country_id == country_id)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = query.order_by(City.city).offset(offset).limit(pagination.size).all()

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )
