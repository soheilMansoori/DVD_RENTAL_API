from datetime import datetime

from pydantic import BaseModel, Field


class CountryBaseSchema(BaseModel):
    country: str = Field(
        ...,
        max_length=50,
        description="country name",
        examples=["iran"],
    )


class CreateCountrySchema(CountryBaseSchema):
    pass


class CountryFiltersSchema(BaseModel):
    country: str | None = Field(None, max_length=50)


class CountryBaseResponseSchema(BaseModel):
    id: int
    country: str
    created_at: datetime
    updated_at: datetime


class CountryResponseSchema(CountryBaseResponseSchema):
    pass
