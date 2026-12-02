from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import PaymentService


def get_current_payment(
    payment_id: Annotated[int, Path(gt=0)],
    payment_service: Annotated[PaymentService, Depends(PaymentService)],
):
    payment = payment_service.get_by_id(payment_id)
    if not payment:
        raise NotFoundException("payment not found")
    return payment
