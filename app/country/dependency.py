from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import CountryService


def get_current_country(
    country_id: Annotated[int, Path(gt=0)],
    country_service: Annotated[CountryService, Depends(CountryService)],
):
    country = country_service.get_by_id(country_id)

    if not country:
        raise NotFoundException("country not found")

    return country
