from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel, Field

if TYPE_CHECKING:
    from app.film.schema import FilmResponseSchema
    from app.store.schema import StoreResponseSchema


class InventoryBaseSchema(BaseModel):
    film_id: int = Field(..., gt=0)
    store_id: int = Field(..., gt=0)


class CreateInventorySchema(InventoryBaseSchema):
    pass


class InventoryFiltersSchema(BaseModel):
    film_id: int | None = Field(None, gt=0)
    store_id: int | None = Field(None, gt=0)


class InventoryBaseResponseSchema(BaseModel):
    id: int
    film_id: int
    store_id: int
    created_at: datetime
    updated_at: datetime


class InventoryResponseSchema(InventoryBaseResponseSchema):
    pass


class InventoryDetailResponseSchema(InventoryBaseResponseSchema):
    film: FilmResponseSchema | None
    store: StoreResponseSchema | None


from app.film.schema import FilmResponseSchema  # noqa: E402
from app.store.schema import StoreResponseSchema  # noqa: E402

FilmResponseSchema.model_rebuild()
StoreResponseSchema.model_rebuild()
