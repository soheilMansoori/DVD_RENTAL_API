from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import FilmService


def get_current_film(
    film_id: Annotated[int, Path(gt=0)],
    film_service: Annotated[FilmService, Depends(FilmService)],
):
    film = film_service.get_by_id(film_id)
    if not film:
        raise NotFoundException("film not found")

    return film
