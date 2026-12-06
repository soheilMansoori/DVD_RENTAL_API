from typing import Annotated

from fastapi import APIRouter, Body, Depends, HTTPException, status

from app.actor.dependency import get_current_actor
from app.actor.model import Actor
from app.actor.schema import ActorResponseSchema
from app.actor.service import ActorService
from app.admin.dependency import get_current_admin
from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException
from app.core.schemas import PaginatedResponseSchema
from app.film.dependency import get_current_film
from app.film.model import Film

from .schema import FilmActorResponseSchema
from .service import FilmActorService

router = APIRouter(prefix="/films/{film_id}/actors", tags=["Film Actors"])


@router.get("/", response_model=PaginatedResponseSchema[ActorResponseSchema])
def get_film_actors(
    film: Annotated[Film, Depends(get_current_film)],
    film_actor_service: Annotated[FilmActorService, Depends(FilmActorService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
):
    return film_actor_service.get_actors_by_film(film.id, pagination)


@router.post(
    "/",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_201_CREATED,
    response_model=FilmActorResponseSchema,
)
def add_actor_to_film(
    film: Annotated[Film, Depends(get_current_film)],
    film_actor_service: Annotated[FilmActorService, Depends(FilmActorService)],
    actor_service: Annotated[ActorService, Depends(ActorService)],
    actor_id: Annotated[int, Body(embed=True, gt=0)],
):
    actor = actor_service.get_by_id(actor_id)
    if not actor:
        raise NotFoundException("actor not found")

    if film_actor_service.is_actor_in_film(film.id, actor_id):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="this actor is already assigned to this film",
        )

    return film_actor_service.add_actor_to_film(film.id, actor_id)


@router.delete(
    "/{actor_id}",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_actor_from_film(
    film: Annotated[Film, Depends(get_current_film)],
    film_actor_service: Annotated[FilmActorService, Depends(FilmActorService)],
    actor: Annotated[Actor, Depends(get_current_actor)],
):
    deleted = film_actor_service.delete_actor_from_film(film.id, actor.id)
    if not deleted:
        raise NotFoundException("relation not found")
