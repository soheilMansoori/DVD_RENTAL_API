from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.admin.dependency import get_current_admin
from app.core.dependencies import Pagination
from app.core.schemas import PaginatedResponseSchema
from app.film.schema import FilmResponseSchema

from .dependency import get_current_category
from .model import Category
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
    "/",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_201_CREATED,
    response_model=CategoryResponseSchema,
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
    category: Annotated[Category, Depends(get_current_category)],
):
    return category


@router.delete(
    "/{category_id}",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_category_by_id(
    category_service: Annotated[CategoryService, Depends(CategoryService)],
    category: Annotated[Category, Depends(get_current_category)],
):
    return category_service.delete(category.id)


@router.get(
    "/{category_id}/films",
    response_model=PaginatedResponseSchema[FilmResponseSchema],
)
def get_category_films(
    category: Annotated[Category, Depends(get_current_category)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    category_service: Annotated[CategoryService, Depends(CategoryService)],
):
    return category_service.get_films_by_category(category.id, pagination)
