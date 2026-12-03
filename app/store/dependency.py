from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import StoreService


def get_current_store(
    store_id: Annotated[int, Path(gt=0)],
    store_service: Annotated[StoreService, Depends(StoreService)],
):
    store = store_service.get_by_id(store_id)
    if not store:
        raise NotFoundException("store not found")

    return store
