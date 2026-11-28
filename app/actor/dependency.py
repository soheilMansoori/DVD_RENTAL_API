from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import ActorService


def get_current_actor(
    actor_id: Annotated[int, Path(gt=0)],
    actor_service: Annotated[ActorService, Depends(ActorService)],
):
    actor = actor_service.get_by_id(actor_id)

    if not actor:
        raise NotFoundException("actor not found")

    return actor
