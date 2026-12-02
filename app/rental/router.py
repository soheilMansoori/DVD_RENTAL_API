from typing import Annotated

from fastapi import APIRouter, Depends, Path, status

from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException
from app.core.schemas import PaginatedResponseSchema
from app.customer.service import CustomerService
from app.inventory.service import InventoryService
from app.payment.schema import PaymentResponseSchema
from app.staff.service import StaffService

from .dependency import get_current_rental
from .model import Rental
from .schema import (
    CreateRentalSchema,
    PatchRentalSchema,
    RentalDetailResponseSchema,
    RentalFiltersSchema,
    RentalResponseSchema,
    UpdateRentalSchema,
)
from .service import RentalService

router = APIRouter(prefix="/rentals", tags=["Rentals"])


@router.get("/", response_model=PaginatedResponseSchema[RentalResponseSchema])
def get_all_rentals(
    rental_service: Annotated[RentalService, Depends(RentalService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[RentalFiltersSchema, Depends(RentalFiltersSchema)],
):
    return rental_service.get_all(pagination, filters)


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=RentalResponseSchema
)
def create_rental(
    rental_service: Annotated[RentalService, Depends(RentalService)],
    inventory_service: Annotated[InventoryService, Depends(InventoryService)],
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
    staff_service: Annotated[StaffService, Depends(StaffService)],
    data: CreateRentalSchema,
):
    inventory = inventory_service.get_by_id(data.inventory_id)
    if not inventory:
        raise NotFoundException("inventory not found")

    customer = customer_service.get_by_id(data.customer_id)
    if not customer:
        raise NotFoundException("customer not found")

    staff = staff_service.get_by_id(data.staff_id)
    if not staff:
        raise NotFoundException("staff not found")

    return rental_service.create(data)


@router.get("/{rental_id}", response_model=RentalDetailResponseSchema)
def get_rental_by_id(
    rental: Annotated[Rental, Depends(get_current_rental)],
):
    return rental


@router.put(
    "/{rental_id}",
    dependencies=[Depends(get_current_rental)],
    response_model=RentalResponseSchema,
)
def update_rental_by_id(
    rental_service: Annotated[RentalService, Depends(RentalService)],
    inventory_service: Annotated[InventoryService, Depends(InventoryService)],
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
    staff_service: Annotated[StaffService, Depends(StaffService)],
    rental_id: Annotated[int, Path(gt=0)],
    data: UpdateRentalSchema,
):
    inventory = inventory_service.get_by_id(data.inventory_id)
    if not inventory:
        raise NotFoundException("inventory not found")

    customer = customer_service.get_by_id(data.customer_id)
    if not customer:
        raise NotFoundException("customer not found")

    staff = staff_service.get_by_id(data.staff_id)
    if not staff:
        raise NotFoundException("staff not found")

    return rental_service.update(rental_id, data)


@router.patch(
    "/{rental_id}",
    dependencies=[Depends(get_current_rental)],
    response_model=RentalResponseSchema,
)
def patch_rental_by_id(
    rental_service: Annotated[RentalService, Depends(RentalService)],
    inventory_service: Annotated[InventoryService, Depends(InventoryService)],
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
    staff_service: Annotated[StaffService, Depends(StaffService)],
    rental_id: Annotated[int, Path(gt=0)],
    data: PatchRentalSchema,
):
    if data.inventory_id is not None:
        inventory = inventory_service.get_by_id(data.inventory_id)
        if not inventory:
            raise NotFoundException("inventory not found")

    if data.customer_id is not None:
        customer = customer_service.get_by_id(data.customer_id)
        if not customer:
            raise NotFoundException("customer not found")

    if data.staff_id is not None:
        staff = staff_service.get_by_id(data.staff_id)
        if not staff:
            raise NotFoundException("staff not found")

    return rental_service.patch(rental_id, data)


@router.delete(
    "/{rental_id}",
    dependencies=[Depends(get_current_rental)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_rental_by_id(
    rental_service: Annotated[RentalService, Depends(RentalService)],
    rental_id: Annotated[int, Path(gt=0)],
):
    rental_service.delete(rental_id)


@router.post(
    "/{rental_id}/return",
    dependencies=[Depends(get_current_rental)],
    response_model=RentalResponseSchema,
)
def return_rental(
    rental_id: Annotated[int, Path(gt=0)],
    rental_service: Annotated[RentalService, Depends(RentalService)],
):
    return rental_service.return_rental(rental_id)


@router.get(
    "/{rental_id}/payments",
    dependencies=[Depends(get_current_rental)],
    response_model=PaginatedResponseSchema[PaymentResponseSchema],
)
def get_rental_payments(
    rental_id: Annotated[int, Path(gt=0)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    rental_service: Annotated[RentalService, Depends(RentalService)],
):
    return rental_service.get_payments_by_rental(rental_id, pagination)
