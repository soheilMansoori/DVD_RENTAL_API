from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel, Field

if TYPE_CHECKING:
    from app.address.schema import AddressResponseSchema
    from app.staff.schema import StaffResponseSchema


class BaseStoreSchema(BaseModel):
    manager_staff_id: int | None = Field(None, gt=0)
    address_id: int = Field(..., gt=0)


class CreateStoreSchema(BaseStoreSchema):
    pass


class UpdateStoreSchema(BaseStoreSchema):
    pass


class PatchStoreSchema(BaseModel):
    manager_staff_id: int | None = Field(None, gt=0)
    address_id: int | None = Field(None, gt=0)


class StoreFiltersSchema(PatchStoreSchema):
    pass


class StoreBaseResponseSchema(BaseModel):
    id: int = Field(..., gt=0)
    address_id: int
    manager_staff_id: int | None
    created_at: datetime
    updated_at: datetime


class StoreResponseSchema(StoreBaseResponseSchema):
    pass


class StoreDetailResponseSchema(StoreBaseResponseSchema):
    address: AddressResponseSchema | None
    manager: StaffResponseSchema | None


from app.address.schema import AddressResponseSchema  # noqa: E402
from app.staff.schema import StaffResponseSchema  # noqa: E402

AddressResponseSchema.model_rebuild()
StaffResponseSchema.model_rebuild()
