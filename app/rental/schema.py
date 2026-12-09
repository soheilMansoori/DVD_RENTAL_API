from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel, Field

if TYPE_CHECKING:
    from app.customer.schema import CustomerResponseSchema
    from app.inventory.schema import InventoryResponseSchema
    from app.staff.schema import StaffResponseSchema


class RentalBaseSchema(BaseModel):
    inventory_id: int = Field(..., gt=0)
    customer_id: int = Field(..., gt=0)
    staff_id: int = Field(..., gt=0)
    return_date: datetime | None = None


class CreateRentalSchema(BaseModel):
    inventory_id: int = Field(..., gt=0)
    customer_id: int = Field(..., gt=0)
    staff_id: int = Field(..., gt=0)


class UpdateRentalSchema(RentalBaseSchema):
    pass


class PatchRentalSchema(BaseModel):
    inventory_id: int | None = Field(None, gt=0)
    customer_id: int | None = Field(None, gt=0)
    staff_id: int | None = Field(None, gt=0)
    return_date: datetime | None = None


class RentalFiltersSchema(BaseModel):
    inventory_id: int | None = Field(None, gt=0)
    customer_id: int | None = Field(None, gt=0)
    staff_id: int | None = Field(None, gt=0)


class RentalBaseResponseSchema(BaseModel):
    id: int
    rental_date: datetime
    inventory_id: int
    customer_id: int
    return_date: datetime | None
    staff_id: int
    created_at: datetime
    updated_at: datetime


class RentalResponseSchema(RentalBaseResponseSchema):
    pass


class RentalDetailResponseSchema(RentalBaseResponseSchema):
    inventory: InventoryResponseSchema | None
    customer: CustomerResponseSchema | None
    staff: StaffResponseSchema | None


from app.customer.schema import CustomerResponseSchema  # noqa: E402
from app.inventory.schema import InventoryResponseSchema  # noqa: E402
from app.staff.schema import StaffResponseSchema  # noqa: E402

CustomerResponseSchema.model_rebuild()
InventoryResponseSchema.model_rebuild()
StaffResponseSchema.model_rebuild()
