from typing import Annotated

from fastapi import APIRouter, Body, Depends, HTTPException, status

from app.admin.dependency import get_current_admin
from app.category.dependency import get_current_category
from app.category.model import Category
from app.category.schema import CategoryResponseSchema
from app.category.service import CategoryService
from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException
from app.core.schemas import PaginatedResponseSchema
from app.film.dependency import get_current_film
from app.film.model import Film

from .schema import FilmCategoryResponseSchema
from .service import FilmCategoryService

router = APIRouter(prefix="/films/{film_id}/categories", tags=["Film Categories"])


@router.get("/", response_model=PaginatedResponseSchema[CategoryResponseSchema])
def get_film_categories(
    film: Annotated[Film, Depends(get_current_film)],
    film_category_service: Annotated[FilmCategoryService, Depends(FilmCategoryService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
):
    return film_category_service.get_categories_by_film(film.id, pagination)


@router.post(
    "/",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_201_CREATED,
    response_model=FilmCategoryResponseSchema,
)
def add_category_to_film(
    film: Annotated[Film, Depends(get_current_film)],
    category_service: Annotated[CategoryService, Depends(CategoryService)],
    film_category_service: Annotated[FilmCategoryService, Depends(FilmCategoryService)],
    category_id: Annotated[int, Body(embed=True, gt=0)],
):
    category = category_service.get_by_id(category_id)
    if not category:
        raise NotFoundException("category not found")

    if film_category_service.is_category_in_film(film.id, category_id):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="this category is already assigned to this film",
        )

    return film_category_service.add_category_to_film(film.id, category_id)


@router.delete(
    "/{category_id}",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_category_from_film(
    film: Annotated[Film, Depends(get_current_film)],
    category: Annotated[Category, Depends(get_current_category)],
    film_category_service: Annotated[FilmCategoryService, Depends(FilmCategoryService)],
):

    deleted = film_category_service.delete_category_from_film(film.id, category.id)
    if not deleted:
        raise NotFoundException("category is not assigned to this film")
