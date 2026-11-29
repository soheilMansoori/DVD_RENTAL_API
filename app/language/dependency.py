from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import LanguageService


def get_current_language(
    language_service: Annotated[LanguageService, Depends(LanguageService)],
    language_id: Annotated[int, Path(gt=0)],
):
    language = language_service.get_by_id(language_id)
    if not language:
        raise NotFoundException("language not found")

    return language
