from typing import Annotated

from fastapi import APIRouter, Depends, Path, status

from app.address.service import AddressService
from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException
from app.core.schemas import PaginatedResponseSchema
from app.payment.schema import PaymentResponseSchema
from app.rental.schema import RentalResponseSchema
from app.store.service import StoreService

from .dependency import get_current_customer
from .model import Customer
from .schema import (
    CreateCustomerSchema,
    CustomerDetailResponseSchema,
    CustomerFiltersSchema,
    CustomerResponseSchema,
    PatchCustomerSchema,
    UpdatedCustomerSchema,
)
from .service import CustomerService

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("/", response_model=PaginatedResponseSchema[CustomerResponseSchema])
def get_all_customers(
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[CustomerFiltersSchema, Depends(CustomerFiltersSchema)],
):
    return customer_service.get_all(pagination, filters)


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=CustomerResponseSchema
)
def create_customer(
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
    address_service: Annotated[AddressService, Depends(AddressService)],
    store_service: Annotated[StoreService, Depends(StoreService)],
    data: CreateCustomerSchema,
):
    address = address_service.get_by_id(data.address_id)
    if not address:
        raise NotFoundException("address not found")

    store = store_service.get_by_id(data.store_id)
    if not store:
        raise NotFoundException("store not found")

    return customer_service.create(data)


@router.get("/{customer_id}", response_model=CustomerDetailResponseSchema)
def get_customer_by_id(
    customer: Annotated[Customer, Depends(get_current_customer)],
):
    return customer


@router.put(
    "/{customer_id}",
    dependencies=[Depends(get_current_customer)],
    response_model=CustomerResponseSchema,
)
def update_customer_by_id(
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
    address_service: Annotated[AddressService, Depends(AddressService)],
    store_service: Annotated[StoreService, Depends(StoreService)],
    customer_id: Annotated[int, Path(gt=0)],
    data: UpdatedCustomerSchema,
):
    address = address_service.get_by_id(data.address_id)
    if not address:
        raise NotFoundException("address not found")

    store = store_service.get_by_id(data.store_id)
    if not store:
        raise NotFoundException("store not found")

    return customer_service.update(customer_id, data)


@router.patch(
    "/{customer_id}",
    dependencies=[Depends(get_current_customer)],
    response_model=CustomerResponseSchema,
)
def patch_customer_by_id(
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
    address_service: Annotated[AddressService, Depends(AddressService)],
    store_service: Annotated[StoreService, Depends(StoreService)],
    customer_id: Annotated[int, Path(gt=0)],
    data: PatchCustomerSchema,
):
    if data.address_id is not None:
        address = address_service.get_by_id(data.address_id)
        if not address:
            raise NotFoundException("address not found")

    if data.store_id is not None:
        store = store_service.get_by_id(data.store_id)
        if not store:
            raise NotFoundException("store not found")

    return customer_service.patch(customer_id, data)


@router.delete(
    "/{customer_id}",
    dependencies=[Depends(get_current_customer)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_customer_by_id(
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
    customer_id: Annotated[int, Path(gt=0)],
):
    customer_service.delete(customer_id)


@router.get(
    "/{customer_id}/rentals",
    dependencies=[Depends(get_current_customer)],
    response_model=PaginatedResponseSchema[RentalResponseSchema],
)
def get_customer_rentals(
    customer_id: Annotated[int, Path(gt=0)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
):
    return customer_service.get_rentals_by_customer(customer_id, pagination)


@router.get(
    "/{customer_id}/payments",
    dependencies=[Depends(get_current_customer)],
    response_model=PaginatedResponseSchema[PaymentResponseSchema],
)
def get_customer_payments(
    customer_id: Annotated[int, Path(gt=0)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
):
    return customer_service.get_payments_by_customer(customer_id, pagination)
