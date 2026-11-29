from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import InventoryService


def get_current_inventory(
    inventory_id: Annotated[int, Path(gt=0)],
    inventory_service: Annotated[InventoryService, Depends(InventoryService)],
):
    inventory = inventory_service.get_by_id(inventory_id)
    if not inventory:
        raise NotFoundException("inventory not found")
    return inventory
