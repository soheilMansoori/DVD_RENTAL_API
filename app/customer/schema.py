from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel, EmailStr, Field

if TYPE_CHECKING:
    from app.address.schema import AddressResponseSchema
    from app.store.schema import StoreResponseSchema


class CustomerBaseSchema(BaseModel):
    first_name: str = Field(..., max_length=45)
    last_name: str = Field(..., max_length=45)
    email: EmailStr | None = None
    active: bool = True

    address_id: int = Field(..., gt=0)
    store_id: int = Field(..., gt=0)


class CreateCustomerSchema(CustomerBaseSchema):
    pass


class UpdatedCustomerSchema(CustomerBaseSchema):
    pass


class PatchCustomerSchema(BaseModel):
    first_name: str | None = Field(None, max_length=45)
    last_name: str | None = Field(None, max_length=45)
    email: EmailStr | None = None
    active: bool | None = None
    address_id: int | None = Field(None, gt=0)
    store_id: int | None = Field(None, gt=0)


class CustomerFiltersSchema(PatchCustomerSchema):
    pass


class CustomerBaseResponseSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    active: bool
    address_id: int
    store_id: int
    created_at: datetime
    updated_at: datetime


class CustomerResponseSchema(CustomerBaseResponseSchema):
    pass


class CustomerDetailResponseSchema(CustomerBaseResponseSchema):
    store: StoreResponseSchema | None
    address: AddressResponseSchema | None


from app.address.schema import AddressResponseSchema  # noqa: E402
from app.store.schema import StoreResponseSchema  # noqa: E402

CustomerDetailResponseSchema.model_rebuild()
