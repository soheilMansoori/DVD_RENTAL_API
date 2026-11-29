from datetime import datetime

from pydantic import BaseModel


class FilmActorBaseSchema(BaseModel):
    actor_id: int
    film_id: int


class FilmActorResponseSchema(FilmActorBaseSchema):
    created_at: datetime
    updated_at: datetime
