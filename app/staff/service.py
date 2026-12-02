from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.core.dependencies import Pagination, get_db
from app.core.schemas import PaginatedResponseSchema
from app.payment.model import Payment
from app.rental.model import Rental
from app.store.model import Store

from .model import Staff
from .schema import (
    CreateStaffSchema,
    PatchStaffSchema,
    StaffFiltersSchema,
    UpdatedStaffSchema,
)


class StaffService:
    def __init__(self, db: Annotated[Session, Depends(get_db)]) -> None:
        self.db: Session = db
        self.model = Staff

    def get_all(
        self, pagination: Pagination, filters: StaffFiltersSchema
    ) -> PaginatedResponseSchema[Staff]:
        query = self.db.query(self.model)

        if filters.first_name:
            query = query.filter(self.model.first_name.ilike(f"%{filters.first_name}%"))

        if filters.last_name:
            query = query.filter(self.model.last_name.ilike(f"%{filters.last_name}%"))

        if filters.email:
            query = query.filter(self.model.email.ilike(f"%{filters.email}%"))

        if filters.store_id is not None:
            query = query.filter(self.model.store_id == filters.store_id)

        if filters.address_id is not None:
            query = query.filter(self.model.address_id == filters.address_id)

        if filters.active is not None:
            query = query.filter(self.model.active == filters.active)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = (
            query.order_by(self.model.id).offset(offset).limit(pagination.size).all()
        )

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )

    def get_by_id(self, staff_id: int) -> Staff | None:
        return (
            self.db.query(self.model)
            .options(
                joinedload(self.model.address),
                joinedload(self.model.store),
            )
            .filter_by(id=staff_id)
            .one_or_none()
        )

    def create(self, data: CreateStaffSchema) -> Staff:
        if hasattr(data, "username") and data.username:
            exists = (
                self.db.query(self.model)
                .filter(self.model.username == data.username)
                .first()
            )
            if exists:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="username already exists",
                )

        new_staff = self.model(**data.model_dump())
        self.db.add(new_staff)
        self.db.commit()
        self.db.refresh(new_staff)
        return new_staff

    def update(self, staff_id: int, data: UpdatedStaffSchema) -> Staff | None:
        staff = self.get_by_id(staff_id)
        if not staff:
            return None

        update_data = data.model_dump()
        for key, value in update_data.items():
            setattr(staff, key, value)

        self.db.commit()
        self.db.refresh(staff)
        return staff

    def patch(self, staff_id: int, data: PatchStaffSchema) -> Staff | None:
        staff = self.get_by_id(staff_id)
        if not staff:
            return None

        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(staff, key, value)

        self.db.commit()
        self.db.refresh(staff)
        return staff

    def delete(self, staff_id: int) -> Staff | None:
        staff = self.get_by_id(staff_id)
        if not staff:
            return None

        if self.db.query(Store).filter(Store.manager_staff_id == staff_id).count() > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Cannot delete staff that is manager of a store",
            )

        if self.db.query(Rental).filter(Rental.staff_id == staff_id).count() > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="cannot delete staff that has rentals",
            )

        if self.db.query(Payment).filter(Payment.staff_id == staff_id).count() > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="cannot delete staff that has payments",
            )

        self.db.delete(staff)
        self.db.commit()
        return staff

    def get_rentals_by_staff(
        self, staff_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[Rental]:
        query = self.db.query(Rental).filter(Rental.staff_id == staff_id)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = (
            query.order_by(Rental.id.desc()).offset(offset).limit(pagination.size).all()
        )

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )

    def get_payments_by_staff(
        self, staff_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[Payment]:
        query = self.db.query(Payment).filter(Payment.staff_id == staff_id)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = (
            query.order_by(Payment.id.desc())
            .offset(offset)
            .limit(pagination.size)
            .all()
        )

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )
