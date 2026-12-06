from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.address.schema import AddressResponseSchema
from app.admin.dependency import get_current_admin
from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException
from app.core.schemas import PaginatedResponseSchema
from app.country.service import CountryService

from .dependency import get_current_city
from .model import City
from .schema import (
    CityDetailResponseSchema,
    CityFiltersSchema,
    CityResponseSchema,
    CreateCitySchema,
)
from .service import CityService

router = APIRouter(prefix="/cities", tags=["Cities"])


@router.get("/", response_model=PaginatedResponseSchema[CityResponseSchema])
def get_all_cities(
    city_service: Annotated[CityService, Depends(CityService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[CityFiltersSchema, Depends(CityFiltersSchema)],
):
    return city_service.get_all(pagination, filters)


@router.post(
    "/",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_201_CREATED,
    response_model=CityResponseSchema,
)
def create_city(
    city_service: Annotated[CityService, Depends(CityService)],
    country_service: Annotated[CountryService, Depends(CountryService)],
    data: CreateCitySchema,
):
    country = country_service.get_by_id(data.country_id)
    if not country:
        raise NotFoundException("country not found")

    return city_service.create(data)


@router.get("/{city_id}", response_model=CityDetailResponseSchema)
def get_city_by_id(city: Annotated[dict, Depends(get_current_city)]):
    return city


@router.delete(
    "/{city_id}",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_city_by_id(
    city_service: Annotated[CityService, Depends(CityService)],
    city: Annotated[City, Depends(get_current_city)],
):
    return city_service.delete(city.id)


@router.get(
    "/{city_id}/addresses",
    dependencies=[Depends(get_current_admin)],
    response_model=PaginatedResponseSchema[AddressResponseSchema],
)
def get_city_addresses(
    city: Annotated[City, Depends(get_current_city)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    city_service: Annotated[CityService, Depends(CityService)],
):
    return city_service.get_addresses_by_city(city.id, pagination)
