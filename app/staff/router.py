from typing import Annotated

from fastapi import APIRouter, Depends, Path, status

from app.address.service import AddressService
from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException
from app.core.schemas import PaginatedResponseSchema
from app.payment.schema import PaymentResponseSchema
from app.rental.schema import RentalResponseSchema
from app.store.service import StoreService

from .dependency import get_current_staff
from .model import Staff
from .schema import (
    CreateStaffSchema,
    PatchStaffSchema,
    StaffDetailResponseSchema,
    StaffFiltersSchema,
    StaffResponseSchema,
    UpdatedStaffSchema,
)
from .service import StaffService

router = APIRouter(prefix="/staffs", tags=["Staffs"])


@router.get("/", response_model=PaginatedResponseSchema[StaffResponseSchema])
def get_all_staffs(
    staff_service: Annotated[StaffService, Depends(StaffService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[StaffFiltersSchema, Depends(StaffFiltersSchema)],
):
    return staff_service.get_all(pagination, filters)


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=StaffResponseSchema
)
def create_staff(
    staff_service: Annotated[StaffService, Depends(StaffService)],
    address_service: Annotated[AddressService, Depends(AddressService)],
    store_service: Annotated[StoreService, Depends(StoreService)],
    data: CreateStaffSchema,
):
    address = address_service.get_by_id(data.address_id)
    if not address:
        raise NotFoundException("address not found")

    store = store_service.get_by_id(data.store_id)
    if not store:
        raise NotFoundException("store not found")

    return staff_service.create(data)


@router.get("/{staff_id}", response_model=StaffDetailResponseSchema)
def get_staff_by_id(
    staff: Annotated[Staff, Depends(get_current_staff)],
):
    return staff


@router.put(
    "/{staff_id}",
    dependencies=[Depends(get_current_staff)],
    response_model=StaffResponseSchema,
)
def update_staff_by_id(
    staff_service: Annotated[StaffService, Depends(StaffService)],
    address_service: Annotated[AddressService, Depends(AddressService)],
    store_service: Annotated[StoreService, Depends(StoreService)],
    staff_id: Annotated[int, Path(gt=0)],
    data: UpdatedStaffSchema,
):
    address = address_service.get_by_id(data.address_id)
    if not address:
        raise NotFoundException("address not found")

    store = store_service.get_by_id(data.store_id)
    if not store:
        raise NotFoundException("store not found")

    return staff_service.update(staff_id, data)


@router.patch(
    "/{staff_id}",
    dependencies=[Depends(get_current_staff)],
    response_model=StaffResponseSchema,
)
def patch_staff_by_id(
    staff_service: Annotated[StaffService, Depends(StaffService)],
    address_service: Annotated[AddressService, Depends(AddressService)],
    store_service: Annotated[StoreService, Depends(StoreService)],
    staff_id: Annotated[int, Path(gt=0)],
    data: PatchStaffSchema,
):
    if data.address_id is not None:
        address = address_service.get_by_id(data.address_id)
        if not address:
            raise NotFoundException("address not found")

    if data.store_id is not None:
        store = store_service.get_by_id(data.store_id)
        if not store:
            raise NotFoundException("store not found")

    return staff_service.patch(staff_id, data)


@router.delete(
    "/{staff_id}",
    dependencies=[Depends(get_current_staff)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_staff_by_id(
    staff_service: Annotated[StaffService, Depends(StaffService)],
    staff_id: Annotated[int, Path(gt=0)],
):
    staff_service.delete(staff_id)


@router.get(
    "/{staff_id}/rentals",
    dependencies=[Depends(get_current_staff)],
    response_model=PaginatedResponseSchema[RentalResponseSchema],
)
def get_staff_rentals(
    staff_id: Annotated[int, Path(gt=0)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    staff_service: Annotated[StaffService, Depends(StaffService)],
):
    return staff_service.get_rentals_by_staff(staff_id, pagination)


@router.get(
    "/{staff_id}/payments",
    dependencies=[Depends(get_current_staff)],
    response_model=PaginatedResponseSchema[PaymentResponseSchema],
)
def get_staff_payments(
    staff_id: Annotated[int, Path(gt=0)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    staff_service: Annotated[StaffService, Depends(StaffService)],
):
    return staff_service.get_payments_by_staff(staff_id, pagination)
