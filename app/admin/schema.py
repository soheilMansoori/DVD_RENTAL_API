from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class AdminBaseSchema(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)


class CreateAdminSchema(AdminBaseSchema):
    password: str = Field(..., min_length=6, max_length=100)
    is_super_admin: bool = False


class PatchAdminSchema(BaseModel):
    email: EmailStr | None = None
    username: str | None = Field(None, min_length=3, max_length=50)
    is_active: bool | None = None
    is_super_admin: bool | None = None


class AdminResponseSchema(BaseModel):
    id: int
    email: str
    username: str
    is_active: bool
    is_super_admin: bool
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class AdminLoginSchema(BaseModel):
    username: str
    password: str


class AdminTokenSchema(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class AdminChangePasswordSchema(BaseModel):
    current_password: str
    new_password: str = Field(..., min_length=6, max_length=100)
