from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel, EmailStr, Field, field_serializer

from app.core.security import hash_password

if TYPE_CHECKING:
    from app.address.schema import AddressResponseSchema
    from app.store.schema import StoreResponseSchema


class StaffBaseSchema(BaseModel):
    first_name: str = Field(..., max_length=45)
    last_name: str = Field(..., max_length=45)
    username: str = Field(..., max_length=16)
    email: EmailStr | None = None
    password: str | None = None
    active: bool = True

    address_id: int = Field(..., gt=0)
    store_id: int = Field(..., gt=0)

    @field_serializer("password")
    def serialize_password(self, value: str | None) -> str | None:
        if value is None:
            return None
        return hash_password(value)


class CreateStaffSchema(StaffBaseSchema):
    pass


class UpdatedStaffSchema(StaffBaseSchema):
    pass


class PatchStaffSchema(BaseModel):
    first_name: str | None = Field(None, max_length=45)
    last_name: str | None = Field(None, max_length=45)
    username: str | None = Field(None, max_length=16)
    email: EmailStr | None = None
    password: str | None = None
    active: bool | None = None
    address_id: int | None = Field(None, gt=0)
    store_id: int | None = Field(None, gt=0)

    @field_serializer("password")
    def serialize_password(self, value: str | None) -> str | None:
        if value is None:
            return None
        return hash_password(value)


class StaffFiltersSchema(BaseModel):
    first_name: str | None = Field(None, max_length=45)
    last_name: str | None = Field(None, max_length=45)
    username: str | None = Field(None, max_length=16)
    email: EmailStr | None = None
    active: bool | None = None
    address_id: int | None = Field(None, gt=0)
    store_id: int | None = Field(None, gt=0)


class StaffBaseResponseSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str | None
    active: bool
    address_id: int
    store_id: int
    created_at: datetime
    updated_at: datetime


class StaffResponseSchema(StaffBaseResponseSchema):
    pass


class StaffDetailResponseSchema(StaffBaseResponseSchema):
    address: AddressResponseSchema | None
    store: StoreResponseSchema | None


from app.address.schema import AddressResponseSchema  # noqa: E402
from app.store.schema import StoreResponseSchema  # noqa: E402

AddressResponseSchema.model_rebuild()
StoreResponseSchema.model_rebuild()
