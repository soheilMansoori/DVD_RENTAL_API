from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import Pagination, get_db
from app.core.exceptions import (
    ConflictException,
    ForbiddenException,
    UnauthorizedException,
)
from app.core.schemas import PaginatedResponseSchema
from app.core.security import (
    generate_access_token,
    generate_refresh_token,
    hash_password,
    verify_password,
)

from .model import Admin
from .schema import (
    AdminChangePasswordSchema,
    AdminLoginSchema,
    CreateAdminSchema,
    PatchAdminSchema,
)


class AdminService:
    def __init__(self, db: Annotated[Session, Depends(get_db)]) -> None:
        self.db: Session = db
        self.model = Admin

    def get_all(self, pagination: Pagination) -> PaginatedResponseSchema[Admin]:
        query = self.db.query(self.model)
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

    def get_by_id(self, admin_id: int) -> Admin | None:
        return self.db.query(self.model).filter_by(id=admin_id).one_or_none()

    def get_by_username(self, username: str) -> Admin | None:
        return (
            self.db.query(self.model)
            .filter(self.model.username == username)
            .one_or_none()
        )

    def get_by_email(self, email: str) -> Admin | None:
        return self.db.query(self.model).filter(self.model.email == email).one_or_none()

    def create(self, data: CreateAdminSchema) -> Admin:
        if self.get_by_username(data.username):
            raise ConflictException("username already exists")

        if self.get_by_email(data.email):
            raise ConflictException("email already exists")

        admin = self.model(
            email=data.email,
            username=data.username,
            password=hash_password(data.password),
            is_super_admin=data.is_super_admin,
        )
        self.db.add(admin)
        self.db.commit()
        self.db.refresh(admin)
        return admin

    def patch(self, admin_id: int, data: PatchAdminSchema) -> Admin | None:
        admin = self.get_by_id(admin_id)
        if not admin:
            return None

        update_data = data.model_dump(exclude_unset=True)

        if "username" in update_data:
            existing = self.get_by_username(update_data["username"])
            if existing and existing.id != admin_id:
                raise ConflictException("username already exists")

        if "email" in update_data:
            existing = self.get_by_email(update_data["email"])
            if existing and existing.id != admin_id:
                raise ConflictException("email already exists")

        for key, value in update_data.items():
            setattr(admin, key, value)

        self.db.commit()
        self.db.refresh(admin)
        return admin

    def delete(self, admin_id: int) -> None:
        admin = self.get_by_id(admin_id)
        if not admin:
            return
        self.db.delete(admin)
        self.db.commit()

    def login(self, data: AdminLoginSchema) -> dict:
        admin = self.get_by_username(data.username)
        if not admin or not verify_password(data.password, admin.password):
            raise UnauthorizedException("invalid username or password")

        if not admin.is_active:
            raise ForbiddenException("admin account is inactive")

        return {
            "access_token": generate_access_token(admin.id),
            "refresh_token": generate_refresh_token(admin.id),
            "token_type": "bearer",
        }

    def change_password(self, admin: Admin, data: AdminChangePasswordSchema) -> None:
        if not verify_password(data.current_password, admin.password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="current password is incorrect",
            )

        admin.password = hash_password(data.new_password)
        self.db.commit()
