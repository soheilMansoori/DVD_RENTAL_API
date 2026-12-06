from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.admin.dependency import get_current_admin
from app.city.service import CityService
from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException
from app.core.schemas import PaginatedResponseSchema

from .dependency import get_current_address
from .model import Address
from .schema import (
    AddressDetailResponseSchema,
    AddressFiltersSchema,
    AddressResponseSchema,
    CreateAddressSchema,
    PatchAddressSchema,
    UpdateAddressSchema,
)
from .service import AddressService

router = APIRouter(
    prefix="/addresses",
    dependencies=[Depends(get_current_admin)],
    tags=["Addresses"],
)


@router.get("/", response_model=PaginatedResponseSchema[AddressResponseSchema])
def get_all_addresses(
    address_service: Annotated[AddressService, Depends(AddressService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[AddressFiltersSchema, Depends(AddressFiltersSchema)],
):
    return address_service.get_all(pagination, filters)


@router.post(
    "/", response_model=AddressResponseSchema, status_code=status.HTTP_201_CREATED
)
def create_address(
    address_service: Annotated[AddressService, Depends(AddressService)],
    city_service: Annotated[CityService, Depends(CityService)],
    data: CreateAddressSchema,
):
    city = city_service.get_by_id(data.city_id)
    if not city:
        raise NotFoundException("city not found")

    return address_service.create(data)


@router.get("/{address_id}", response_model=AddressDetailResponseSchema)
def get_address_by_id(address: Annotated[dict, Depends(get_current_address)]):
    return address


@router.put(
    "/{address_id}",
    response_model=AddressResponseSchema,
)
def update_address_by_id(
    data: UpdateAddressSchema,
    address_service: Annotated[AddressService, Depends(AddressService)],
    city_service: Annotated[CityService, Depends(CityService)],
    address: Annotated[Address, Depends(get_current_address)],
):
    city = city_service.get_by_id(data.city_id)
    if not city:
        raise NotFoundException("city not found")

    return address_service.update(address.id, data)


@router.patch(
    "/{address_id}",
    response_model=AddressResponseSchema,
)
def patch_address_by_id(
    data: PatchAddressSchema,
    address_service: Annotated[AddressService, Depends(AddressService)],
    city_service: Annotated[CityService, Depends(CityService)],
    address: Annotated[Address, Depends(get_current_address)],
):
    if data.city_id:
        city = city_service.get_by_id(data.city_id)
        if not city:
            raise NotFoundException("city not found")

    return address_service.patch(address.id, data)


@router.delete(
    "/{address_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_address_by_id(
    address_service: Annotated[AddressService, Depends(AddressService)],
    address: Annotated[Address, Depends(get_current_address)],
):
    address_service.delete(address.id)
