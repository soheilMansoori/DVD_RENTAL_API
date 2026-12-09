from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel, Field

if TYPE_CHECKING:
    from app.language.schema import LanguageResponseSchema


class FilmBaseSchema(BaseModel):
    title: str = Field(
        ...,
        min_length=1,
        max_length=128,
        description="film title",
    )
    description: str | None = Field(
        None,
        max_length=256,
        description="film description",
    )
    release_year: int | None = Field(
        None,
        ge=1950,
        le=datetime.now().year,
        description="film release year",
    )
    language_id: int = Field(..., gt=0)
    rental_duration: int = Field(..., gt=0, description="rental duration in days")
    rental_rate: float = Field(..., ge=0.0, description="rental rate price")
    length: int | None = Field(None, gt=0, description="film length in minutes")
    replacement_cost: float = Field(..., ge=0.0, description="replacement cost price")


class CreateFilmSchema(FilmBaseSchema):
    pass


class UpdateFilmSchema(FilmBaseSchema):
    pass


class PatchFilmSchema(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=128)
    description: str | None = Field(None, max_length=256)
    release_year: int | None = Field(None, ge=1950, le=datetime.now().year)
    language_id: int | None = Field(None, gt=0)
    rental_duration: int | None = Field(None, gt=0)
    rental_rate: float | None = Field(None, ge=0.0)
    length: int | None = Field(None, gt=0)
    replacement_cost: float | None = Field(None, ge=0.0)


class FilmFiltersSchema(PatchFilmSchema):
    pass


class FilmBaseResponseSchema(BaseModel):
    id: int
    title: str
    description: str
    release_year: int
    language_id: int
    rental_duration: int
    rental_rate: float
    length: int
    replacement_cost: float
    created_at: datetime
    updated_at: datetime


class FilmResponseSchema(FilmBaseResponseSchema):
    pass


class FilmDetailResponseSchema(FilmBaseResponseSchema):
    language: LanguageResponseSchema | None


from app.language.schema import LanguageResponseSchema  # noqa: E402

LanguageResponseSchema.model_rebuild()
