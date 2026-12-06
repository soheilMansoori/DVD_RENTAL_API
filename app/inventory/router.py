from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.admin.dependency import get_current_admin
from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException
from app.core.schemas import PaginatedResponseSchema
from app.film.service import FilmService
from app.rental.schema import RentalResponseSchema
from app.store.service import StoreService

from .dependency import get_current_inventory
from .model import Inventory
from .schema import (
    CreateInventorySchema,
    InventoryDetailResponseSchema,
    InventoryFiltersSchema,
    InventoryResponseSchema,
)
from .service import InventoryService

router = APIRouter(
    prefix="/inventories",
    dependencies=[Depends(get_current_admin)],
    tags=["Inventories"],
)


@router.get("/", response_model=PaginatedResponseSchema[InventoryResponseSchema])
def get_all_inventories(
    inventory_service: Annotated[InventoryService, Depends(InventoryService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[InventoryFiltersSchema, Depends(InventoryFiltersSchema)],
):
    return inventory_service.get_all(pagination, filters)


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=InventoryResponseSchema
)
def create_inventory(
    inventory_service: Annotated[InventoryService, Depends(InventoryService)],
    film_service: Annotated[FilmService, Depends(FilmService)],
    store_service: Annotated[StoreService, Depends(StoreService)],
    data: CreateInventorySchema,
):
    film = film_service.get_by_id(data.film_id)
    if not film:
        raise NotFoundException("film not found")

    store = store_service.get_by_id(data.store_id)
    if not store:
        raise NotFoundException("store not found")

    return inventory_service.create(data)


@router.get("/{inventory_id}", response_model=InventoryDetailResponseSchema)
def get_inventory_by_id(
    inventory: Annotated[Inventory, Depends(get_current_inventory)],
):
    return inventory


@router.delete(
    "/{inventory_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_inventory_by_id(
    inventory: Annotated[Inventory, Depends(get_current_inventory)],
    inventory_service: Annotated[InventoryService, Depends(InventoryService)],
):
    inventory_service.delete(inventory.id)


@router.get(
    "/{inventory_id}/rentals",
    response_model=PaginatedResponseSchema[RentalResponseSchema],
)
def get_inventory_rentals(
    inventory: Annotated[Inventory, Depends(get_current_inventory)],
    inventory_service: Annotated[InventoryService, Depends(InventoryService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
):
    return inventory_service.get_rentals_by_inventory(inventory.id, pagination)
