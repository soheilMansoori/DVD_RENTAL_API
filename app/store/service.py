from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.core.dependencies import Pagination, get_db
from app.core.schemas import PaginatedResponseSchema
from app.customer.model import Customer
from app.inventory.model import Inventory
from app.staff.model import Staff

from .model import Store
from .schema import (
    CreateStoreSchema,
    PatchStoreSchema,
    StoreFiltersSchema,
    UpdateStoreSchema,
)


class StoreService:
    def __init__(self, db: Annotated[Session, Depends(get_db)]) -> None:
        self.db: Session = db
        self.model = Store

    def get_all(
        self, pagination: Pagination, filters: StoreFiltersSchema
    ) -> PaginatedResponseSchema[Store]:
        query = self.db.query(self.model)

        if filters.manager_staff_id is not None:
            query = query.filter(
                self.model.manager_staff_id == filters.manager_staff_id
            )

        if filters.address_id is not None:
            query = query.filter(self.model.address_id == filters.address_id)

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

    def get_by_id(self, store_id: int) -> Store | None:
        return (
            self.db.query(self.model)
            .options(
                joinedload(self.model.address),
                joinedload(self.model.manager),
            )
            .filter_by(id=store_id)
            .one_or_none()
        )

    def create(self, data: CreateStoreSchema) -> Store:
        if self.is_address_in_store(data.address_id):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="this address is already assigned to another store",
            )

        new_store = self.model(**data.model_dump())
        self.db.add(new_store)
        self.db.commit()
        self.db.refresh(new_store)
        return new_store

    def update(self, store_id: int, data: UpdateStoreSchema) -> Store | None:
        store = self.get_by_id(store_id)
        if not store:
            return None

        if data.address_id != store.address_id and self.is_address_in_store(
            data.address_id
        ):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="this address is already assigned to another store",
            )

        update_data = data.model_dump()
        for key, value in update_data.items():
            setattr(store, key, value)

        self.db.commit()
        self.db.refresh(store)
        return store

    def patch(self, store_id: int, data: PatchStoreSchema) -> Store | None:
        store = self.get_by_id(store_id)
        if not store:
            return None

        if (
            data.address_id is not None and data.address_id != store.address_id
        ) and self.is_address_in_store(data.address_id):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="this address is already assigned to another store",
            )

        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(store, key, value)

        self.db.commit()
        self.db.refresh(store)
        return store

    def delete(self, store_id: int) -> None:
        store = self.get_by_id(store_id)
        if not store:
            return

        if self.db.query(Staff).filter(Staff.store_id == store_id).count() > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="cannot delete store that has staff",
            )

        if self.db.query(Customer).filter(Customer.store_id == store_id).count() > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="cannot delete store that has customers",
            )

        if self.db.query(Inventory).filter(Inventory.store_id == store_id).count() > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="cannot delete store that has inventory",
            )

        self.db.delete(store)
        self.db.commit()

    def is_address_in_store(self, address_id: int) -> bool:
        return (
            self.db.query(self.model)
            .filter(self.model.address_id == address_id)
            .first()
            is not None
        )

    def get_staffs_by_store(
        self, store_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[Staff]:
        query = self.db.query(Staff).filter(Staff.store_id == store_id)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = query.order_by(Staff.id).offset(offset).limit(pagination.size).all()

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )

    def get_customers_by_store(
        self, store_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[Customer]:
        query = self.db.query(Customer).filter(Customer.store_id == store_id)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = query.order_by(Customer.id).offset(offset).limit(pagination.size).all()

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )

    def get_inventories_by_store(
        self, store_id: int, pagination: Pagination
    ) -> PaginatedResponseSchema[Inventory]:
        query = self.db.query(Inventory).filter(Inventory.store_id == store_id)

        total = query.count()
        offset = (pagination.page - 1) * pagination.size
        items = query.order_by(Inventory.id).offset(offset).limit(pagination.size).all()

        return PaginatedResponseSchema(
            items=items,
            total=total,
            page=pagination.page,
            size=pagination.size,
        )
