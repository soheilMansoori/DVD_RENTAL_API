from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.address.service import AddressService
from app.admin.dependency import get_current_admin
from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException
from app.core.schemas import PaginatedResponseSchema
from app.customer.schema import CustomerResponseSchema
from app.inventory.schema import InventoryResponseSchema
from app.staff.schema import StaffResponseSchema
from app.staff.service import StaffService

from .dependency import get_current_store
from .model import Store
from .schema import (
    CreateStoreSchema,
    PatchStoreSchema,
    StoreDetailResponseSchema,
    StoreFiltersSchema,
    StoreResponseSchema,
    UpdateStoreSchema,
)
from .service import StoreService

router = APIRouter(
    prefix="/stores",
    dependencies=[Depends(get_current_admin)],
    tags=["Stores"],
)


@router.get("/", response_model=PaginatedResponseSchema[StoreResponseSchema])
def get_all_stores(
    store_service: Annotated[StoreService, Depends(StoreService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[StoreFiltersSchema, Depends(StoreFiltersSchema)],
):
    return store_service.get_all(pagination, filters)


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=StoreResponseSchema,
)
def create_store(
    store_service: Annotated[StoreService, Depends(StoreService)],
    address_service: Annotated[AddressService, Depends(AddressService)],
    staff_service: Annotated[StaffService, Depends(StaffService)],
    data: CreateStoreSchema,
):
    address = address_service.get_by_id(data.address_id)
    if not address:
        raise NotFoundException("address not found")

    if data.manager_staff_id is not None:
        staff = staff_service.get_by_id(data.manager_staff_id)
        if not staff:
            raise NotFoundException("staff not found")

    return store_service.create(data)


@router.get("/{store_id}", response_model=StoreDetailResponseSchema)
def get_store_by_id(store: Annotated[Store, Depends(get_current_store)]):
    return store


@router.put("/{store_id}", response_model=StoreResponseSchema)
def update_store_by_id(
    store: Annotated[Store, Depends(get_current_store)],
    store_service: Annotated[StoreService, Depends(StoreService)],
    address_service: Annotated[AddressService, Depends(AddressService)],
    staff_service: Annotated[StaffService, Depends(StaffService)],
    data: UpdateStoreSchema,
):
    address = address_service.get_by_id(data.address_id)
    if not address:
        raise NotFoundException("address not found")

    if data.manager_staff_id is not None:
        staff = staff_service.get_by_id(data.manager_staff_id)
        if not staff:
            raise NotFoundException("staff not found")

    return store_service.update(store.id, data)


@router.patch("/{store_id}", response_model=StoreResponseSchema)
def patch_store_by_id(
    store: Annotated[Store, Depends(get_current_store)],
    store_service: Annotated[StoreService, Depends(StoreService)],
    address_service: Annotated[AddressService, Depends(AddressService)],
    staff_service: Annotated[StaffService, Depends(StaffService)],
    data: PatchStoreSchema,
):
    if data.address_id is not None:
        address = address_service.get_by_id(data.address_id)
        if not address:
            raise NotFoundException("address not found")

    if data.manager_staff_id is not None:
        staff = staff_service.get_by_id(data.manager_staff_id)
        if not staff:
            raise NotFoundException("staff not found")

    return store_service.patch(store.id, data)


@router.delete("/{store_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_store_by_id(
    store: Annotated[Store, Depends(get_current_store)],
    store_service: Annotated[StoreService, Depends(StoreService)],
):
    store_service.delete(store.id)


@router.get(
    "/{store_id}/staffs",
    response_model=PaginatedResponseSchema[StaffResponseSchema],
)
def get_store_staffs(
    store: Annotated[Store, Depends(get_current_store)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    store_service: Annotated[StoreService, Depends(StoreService)],
):
    return store_service.get_staffs_by_store(store.id, pagination)


@router.get(
    "/{store_id}/customers",
    response_model=PaginatedResponseSchema[CustomerResponseSchema],
)
def get_store_customers(
    store: Annotated[Store, Depends(get_current_store)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    store_service: Annotated[StoreService, Depends(StoreService)],
):
    return store_service.get_customers_by_store(store.id, pagination)


@router.get(
    "/{store_id}/inventories",
    response_model=PaginatedResponseSchema[InventoryResponseSchema],
)
def get_store_inventories(
    store: Annotated[Store, Depends(get_current_store)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    store_service: Annotated[StoreService, Depends(StoreService)],
):
    return store_service.get_inventories_by_store(store.id, pagination)
