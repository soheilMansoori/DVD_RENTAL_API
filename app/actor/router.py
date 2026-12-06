from typing import Annotated

from fastapi import APIRouter, Depends, Path, status

from app.admin.dependency import get_current_admin
from app.core.dependencies import Pagination
from app.core.schemas import PaginatedResponseSchema
from app.film.schema import FilmResponseSchema

from .dependency import get_current_actor
from .model import Actor
from .schema import (
    ActorFiltersSchema,
    ActorResponseSchema,
    CreateActorSchema,
    PatchActorSchema,
    UpdateActorSchema,
)
from .service import ActorService

router = APIRouter(prefix="/actors", tags=["Actors"])


@router.get("/", response_model=PaginatedResponseSchema[ActorResponseSchema])
def get_all_actors(
    actor_service: Annotated[ActorService, Depends(ActorService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    filters: Annotated[ActorFiltersSchema, Depends(ActorFiltersSchema)],
):
    return actor_service.get_all(pagination, filters)


@router.post(
    "/",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_201_CREATED,
    response_model=ActorResponseSchema,
)
def create_actor(
    actor_service: Annotated[ActorService, Depends(ActorService)],
    data: CreateActorSchema,
):
    return actor_service.create(data)


@router.get("/{actor_id}", response_model=ActorResponseSchema)
def get_actor_by_id(actor: Annotated[dict, Depends(get_current_actor)]):
    return actor


@router.patch(
    "/{actor_id}",
    dependencies=[Depends(get_current_admin)],
    response_model=ActorResponseSchema,
)
def patch_actor_by_id(
    actor: Annotated[Actor, Depends(get_current_actor)],
    actor_service: Annotated[ActorService, Depends(ActorService)],
    data: PatchActorSchema,
):
    return actor_service.patch(actor.id, data)


@router.put(
    "/{actor_id}",
    dependencies=[Depends(get_current_admin)],
    response_model=ActorResponseSchema,
)
def update_actor_by_id(
    actor: Annotated[Actor, Depends(get_current_actor)],
    actor_service: Annotated[ActorService, Depends(ActorService)],
    data: UpdateActorSchema,
):
    return actor_service.update(actor.id, data)


@router.delete(
    "/{actor_id}",
    dependencies=[Depends(get_current_admin)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_actor_by_id(
    actor_service: Annotated[ActorService, Depends(ActorService)],
    actor: Annotated[Actor, Depends(get_current_actor)],
):
    return actor_service.delete(actor.id)


@router.get(
    "/{actor_id}/films",
    response_model=PaginatedResponseSchema[FilmResponseSchema],
)
def get_actor_films(
    actor: Annotated[Actor, Depends(get_current_actor)],
    pagination: Annotated[Pagination, Depends(Pagination)],
    actor_service: Annotated[ActorService, Depends(ActorService)],
):
    return actor_service.get_films_by_actor(actor.id, pagination)
