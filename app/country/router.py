from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.admin.dependency import get_current_admin
from app.city.schema import CityResponseSchema
from app.core.dependencies import Pagination
from app.core.schemas import PaginatedResponseSchema

from .dependency import get_current_country
from .model import Country
from .schema import (
    CountryFiltersSchema,
    CountryResponseSchema,
    CreateCountrySchema,
)
from .service import CountryService

router = APIRouter(prefix="/countries", tags=["Countries"])


@router.get("/", response_model=PaginatedResponseSchema[CountryResponseSchema])
def get_all_countries(
    country_service: Annotated[CountryService, Depends(CountryService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[CountryFiltersSchema, Depends(CountryFiltersSchema)],
):
    return country_service.get_all(pagination, filters)


@router.post(
    "/",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_201_CREATED,
    response_model=CountryResponseSchema,
)
def create_country(
    country_service: Annotated[CountryService, Depends(CountryService)],
    data: CreateCountrySchema,
):
    return country_service.create(data)


@router.get("/{country_id}", response_model=CountryResponseSchema)
def get_country_by_id(
    country: Annotated[Country, Depends(get_current_country)],
):
    return country


@router.delete(
    "/{country_id}",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_country_by_id(
    country_service: Annotated[CountryService, Depends(CountryService)],
    country: Annotated[Country, Depends(get_current_country)],
):
    country_service.delete(country.id)


@router.get(
    "/{country_id}/cities",
    dependencies=[Depends(get_current_country)],
    response_model=PaginatedResponseSchema[CityResponseSchema],
)
def get_country_cities(
    country: Annotated[Country, Depends(get_current_country)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    country_service: Annotated[CountryService, Depends(CountryService)],
):
    return country_service.get_cities_by_country(country.id, pagination)
