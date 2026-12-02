from typing import Annotated

from fastapi import Depends, Path

from app.core.exceptions import NotFoundException

from .service import StaffService


def get_current_staff(
    staff_id: Annotated[int, Path(gt=0)],
    staff_service: Annotated[StaffService, Depends(StaffService)],
):
    staff = staff_service.get_by_id(staff_id)
    if not staff:
        raise NotFoundException("staff not found")

    return staff
