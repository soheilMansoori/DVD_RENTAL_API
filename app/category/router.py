from typing import Annotated

from fastapi import APIRouter, Depends, Path, status

from app.core.dependencies import Pagination
from app.core.schemas import PaginatedResponseSchema
from app.film.schema import FilmResponseSchema

from .dependency import get_current_category
from .schema import CategoryFiltersSchema, CategoryResponseSchema, CreateCategorySchema
from .service import CategoryService

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.get("/", response_model=PaginatedResponseSchema[CategoryResponseSchema])
def get_all_categories(
    category_service: Annotated[CategoryService, Depends(CategoryService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[CategoryFiltersSchema, Depends(CategoryFiltersSchema)],
):
    return category_service.get_all(pagination, filters)


@router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=CategoryResponseSchema
)
def create_category(
    category_service: Annotated[CategoryService, Depends(CategoryService)],
    data: CreateCategorySchema,
):
    return category_service.create(data)


@router.get(
    "/{category_id}",
    response_model=CategoryResponseSchema,
)
def get_category_by_id(
    category: Annotated[dict, Depends(get_current_category)],
):
    return category


@router.delete(
    "/{category_id}",
    dependencies=[Depends(get_current_category)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_category_by_id(
    category_service: Annotated[CategoryService, Depends(CategoryService)],
    category_id: Annotated[int, Path(gt=0)],
):
    return category_service.delete(category_id)


@router.get(
    "/{category_id}/films",
    dependencies=[Depends(get_current_category)],
    response_model=PaginatedResponseSchema[FilmResponseSchema],
)
def get_category_films(
    category_id: Annotated[int, Path(gt=0)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    category_service: Annotated[CategoryService, Depends(CategoryService)],
):
    return category_service.get_films_by_category(category_id, pagination)
