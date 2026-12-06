from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.admin.dependency import get_current_admin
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
    "/",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_201_CREATED,
    response_model=FilmResponseSchema,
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
    dependencies=[Depends(get_current_admin)],
    response_model=FilmResponseSchema,
)
def update_film_by_id(
    film: Annotated[Film, Depends(get_current_film)],
    film_service: Annotated[FilmService, Depends(FilmService)],
    language_service: Annotated[LanguageService, Depends(LanguageService)],
    data: UpdateFilmSchema,
):
    language = language_service.get_by_id(data.language_id)
    if not language:
        raise NotFoundException("language not found")

    return film_service.update(film.id, data)


@router.patch(
    "/{film_id}",
    dependencies=[Depends(get_current_admin)],
    response_model=FilmResponseSchema,
)
def patch_film_by_id(
    film: Annotated[Film, Depends(get_current_film)],
    film_service: Annotated[FilmService, Depends(FilmService)],
    language_service: Annotated[LanguageService, Depends(LanguageService)],
    data: PatchFilmSchema,
):
    if data.language_id is not None:
        language = language_service.get_by_id(data.language_id)
        if not language:
            raise NotFoundException("language not found")

    return film_service.patch(film.id, data)


@router.delete(
    "/{film_id}",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_film_by_id(
    film: Annotated[Film, Depends(get_current_film)],
    film_service: Annotated[FilmService, Depends(FilmService)],
):
    film_service.delete(film.id)


@router.get(
    "/{film_id}/inventories",
    dependencies=[Depends(get_current_admin)],
    response_model=PaginatedResponseSchema[InventoryResponseSchema],
)
def get_film_inventories(
    film: Annotated[Film, Depends(get_current_film)],
    film_service: Annotated[FilmService, Depends(FilmService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
):
    return film_service.get_inventories_by_film(film.id, pagination)
