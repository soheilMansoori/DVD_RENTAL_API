from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import CustomerService


def get_current_customer(
    customer_id: Annotated[int, Path(gt=0)],
    customer_service: Annotated[CustomerService, Depends(CustomerService)],
):
    customer = customer_service.get_by_id(customer_id)
    if not customer:
        raise NotFoundException("customer not found")

    return customer
