from datetime import datetime

from pydantic import BaseModel, Field


class LanguageBaseSchema(BaseModel):
    name: str = Field(
        ...,
        min_length=2,
        max_length=20,
        description="language name",
        examples=["english"],
    )


class CreateLanguageSchema(LanguageBaseSchema):
    pass


class LanguageFiltersSchema(BaseModel):
    name: str | None = None


class LanguageResponseSchema(BaseModel):
    id: int
    name: str
    created_at: datetime
    updated_at: datetime
