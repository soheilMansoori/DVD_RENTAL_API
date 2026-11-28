from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import CityService


def get_current_city(
    city_service: Annotated[CityService, Depends(CityService)],
    city_id: Annotated[int, Path(gt=0)],
):
    city = city_service.get_by_id(city_id)

    if not city:
        raise NotFoundException("city not found")

    return city
