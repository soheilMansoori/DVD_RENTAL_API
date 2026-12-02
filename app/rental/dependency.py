from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import RentalService


def get_current_rental(
    rental_id: Annotated[int, Path(gt=0)],
    rental_service: Annotated[RentalService, Depends(RentalService)],
):
    rental = rental_service.get_by_id(rental_id)
    if not rental:
        raise NotFoundException("rental not found")

    return rental
