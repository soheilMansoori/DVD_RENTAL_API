from typing import Annotated

from fastapi import APIRouter, Depends, Path, status

from app.core.dependencies import Pagination
from app.core.schemas import PaginatedResponseSchema
from app.film.schema import FilmResponseSchema

from .dependency import get_current_language
from .model import Language
from .schema import (
    CreateLanguageSchema,
    LanguageFiltersSchema,
    LanguageResponseSchema,
)
from .service import LanguageService

router = APIRouter(prefix="/languages", tags=["Languages"])


@router.get("/", response_model=PaginatedResponseSchema[LanguageResponseSchema])
def get_all_languages(
    language_service: Annotated[LanguageService, Depends(LanguageService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[LanguageFiltersSchema, Depends(LanguageFiltersSchema)],
):
    return language_service.get_all(pagination, filters)


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=LanguageResponseSchema
)
def create_language(
    language_service: Annotated[LanguageService, Depends(LanguageService)],
    data: CreateLanguageSchema,
):
    return language_service.create(data)


@router.get("/{language_id}", response_model=LanguageResponseSchema)
def get_language_by_id(
    language: Annotated[Language, Depends(get_current_language)],
):
    return language


@router.delete(
    "/{language_id}",
    dependencies=[Depends(get_current_language)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_language_by_id(
    language_service: Annotated[LanguageService, Depends(LanguageService)],
    language_id: Annotated[int, Path(gt=0)],
):
    language_service.delete(language_id)


@router.get(
    "/{language_id}/films",
    dependencies=[Depends(get_current_language)],
    response_model=PaginatedResponseSchema[FilmResponseSchema],
)
def get_language_films(
    language_id: Annotated[int, Path(gt=0)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    language_service: Annotated[LanguageService, Depends(LanguageService)],
):
    return language_service.get_films_by_language(language_id, pagination)
