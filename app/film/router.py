from typing import Annotated

from fastapi import APIRouter, Depends, Path, status

from app.actor.schema import ActorResponseSchema
from app.category.schema import CategoryResponseSchema
from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException
from app.core.schemas import PaginatedResponseSchema
from app.inventory.schema import InventoryResponseSchema
from app.language.service import LanguageService

from .dependency import get_current_film
from .model import Film
from .schema import (
    CreateFilmSchema,
    FilmDetailResponseSchema,
    FilmFiltersSchema,
    FilmResponseSchema,
    PatchFilmSchema,
    UpdateFilmSchema,
)
from .service import FilmService

router = APIRouter(prefix="/films", tags=["Films"])


@router.get("/", response_model=PaginatedResponseSchema[FilmResponseSchema])
def get_all_films(
    film_service: Annotated[FilmService, Depends(FilmService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[FilmFiltersSchema, Depends(FilmFiltersSchema)],
):
    return film_service.get_all(pagination, filters)


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=FilmResponseSchema
)
def create_film(
    film_service: Annotated[FilmService, Depends(FilmService)],
    language_service: Annotated[LanguageService, Depends(LanguageService)],
    data: CreateFilmSchema,
):
    language = language_service.get_by_id(data.language_id)
    if not language:
        raise NotFoundException("language not found")

    return film_service.create(data)


@router.get("/{film_id}", response_model=FilmDetailResponseSchema)
def get_film_by_id(
    film: Annotated[Film, Depends(get_current_film)],
):
    return film


@router.put(
    "/{film_id}",
    dependencies=[Depends(get_current_film)],
    response_model=FilmResponseSchema,
)
def update_film_by_id(
    film_service: Annotated[FilmService, Depends(FilmService)],
    language_service: Annotated[LanguageService, Depends(LanguageService)],
    film_id: Annotated[int, Path(gt=0)],
    data: UpdateFilmSchema,
):
    language = language_service.get_by_id(data.language_id)
    if not language:
        raise NotFoundException("language not found")

    return film_service.update(film_id, data)


@router.patch(
    "/{film_id}",
    dependencies=[Depends(get_current_film)],
    response_model=FilmResponseSchema,
)
def patch_film_by_id(
    film_service: Annotated[FilmService, Depends(FilmService)],
    language_service: Annotated[LanguageService, Depends(LanguageService)],
    film_id: Annotated[int, Path(gt=0)],
    data: PatchFilmSchema,
):
    if data.language_id is not None:
        language = language_service.get_by_id(data.language_id)
        if not language:
            raise NotFoundException("language not found")

    return film_service.patch(film_id, data)


@router.delete(
    "/{film_id}",
    dependencies=[Depends(get_current_film)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_film_by_id(
    film_service: Annotated[FilmService, Depends(FilmService)],
    film_id: Annotated[int, Path(gt=0)],
):
    film_service.delete(film_id)


@router.get(
    "/{film_id}/actors",
    dependencies=[Depends(get_current_film)],
    response_model=PaginatedResponseSchema[ActorResponseSchema],
)
def get_film_actors(
    film_id: Annotated[int, Path(gt=0)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    film_service: Annotated[FilmService, Depends(FilmService)],
):
    return film_service.get_actors_by_film(film_id, pagination)


@router.get(
    "/{film_id}/categories",
    dependencies=[Depends(get_current_film)],
    response_model=PaginatedResponseSchema[CategoryResponseSchema],
)
def get_film_categories(
    film_id: Annotated[int, Path(gt=0)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    film_service: Annotated[FilmService, Depends(FilmService)],
):
    return film_service.get_categories_by_film(film_id, pagination)


@router.get(
    "/{film_id}/inventories",
    dependencies=[Depends(get_current_film)],
    response_model=PaginatedResponseSchema[InventoryResponseSchema],
)
def get_film_inventories(
    film_id: Annotated[int, Path(gt=0)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    film_service: Annotated[FilmService, Depends(FilmService)],
):
    return film_service.get_inventories_by_film(film_id, pagination)
