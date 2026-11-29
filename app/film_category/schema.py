from datetime import datetime

from pydantic import BaseModel


class FilmCategoryBaseSchema(BaseModel):
    film_id: int
    category_id: int


class FilmCategoryResponseSchema(FilmCategoryBaseSchema):
    created_at: datetime
    updated_at: datetime
