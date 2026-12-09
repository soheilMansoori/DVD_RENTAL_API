from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from pydantic import BaseModel, Field

if TYPE_CHECKING:
    from app.customer.schema import CustomerResponseSchema
    from app.rental.schema import RentalResponseSchema
    from app.staff.schema import StaffResponseSchema


class PaymentBaseSchema(BaseModel):
    customer_id: int = Field(..., gt=0)
    staff_id: int = Field(..., gt=0)
    rental_id: int = Field(..., gt=0)
    amount: Decimal = Field(..., gt=0, max_digits=5, decimal_places=2)


class CreatePaymentSchema(PaymentBaseSchema):
    pass


class UpdatePaymentSchema(PaymentBaseSchema):
    pass


class PatchPaymentSchema(BaseModel):
    customer_id: int | None = Field(None, gt=0)
    staff_id: int | None = Field(None, gt=0)
    rental_id: int | None = Field(None, gt=0)
    amount: Decimal | None = Field(None, gt=0, max_digits=5, decimal_places=2)


class PaymentFiltersSchema(BaseModel):
    customer_id: int | None = Field(None, gt=0)
    staff_id: int | None = Field(None, gt=0)
    rental_id: int | None = Field(None, gt=0)


class PaymentBaseResponseSchema(BaseModel):
    id: int
    customer_id: int
    staff_id: int
    rental_id: int
    amount: Decimal
    payment_date: datetime
    created_at: datetime
    updated_at: datetime


class PaymentResponseSchema(PaymentBaseResponseSchema):
    pass


class PaymentDetailResponseSchema(PaymentBaseResponseSchema):
    customer: CustomerResponseSchema | None
    staff: StaffResponseSchema | None
    rental: RentalResponseSchema | None


from app.customer.schema import CustomerResponseSchema  # noqa: E402
from app.rental.schema import RentalResponseSchema  # noqa: E402
from app.staff.schema import StaffResponseSchema  # noqa: E402

CustomerResponseSchema.model_rebuild()
RentalResponseSchema.model_rebuild()
StaffResponseSchema.model_rebuild()
