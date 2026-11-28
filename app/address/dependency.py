from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import AddressService


def get_current_address(
    address_id: Annotated[int, Path(gt=0)],
    address_service: Annotated[AddressService, Depends(AddressService)],
):
    address = address_service.get_by_id(address_id)
    if not address:
        raise NotFoundException("address not found")

    return address
