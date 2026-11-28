from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import CategoryService


def get_current_category(
    category_id: Annotated[int, Path(gt=0)],
    category_service: Annotated[CategoryService, Depends(CategoryService)],
):
    category = category_service.get_by_id(category_id)

    if not category:
        raise NotFoundException("category not found")

    return category
