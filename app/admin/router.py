from typing import Annotated

from fastapi import APIRouter, Body, Depends, HTTPException, Path, status

from app.core.dependencies import Pagination
from app.core.exceptions import NotFoundException, UnauthorizedException
from app.core.schemas import PaginatedResponseSchema
from app.core.security import (
    generate_access_token,
    generate_refresh_token,
    verify_refresh_token,
)

from .dependency import get_current_admin, get_current_super_admin
from .model import Admin
from .schema import (
    AdminChangePasswordSchema,
    AdminLoginSchema,
    AdminResponseSchema,
    AdminTokenSchema,
    CreateAdminSchema,
    PatchAdminSchema,
)
from .service import AdminService

router = APIRouter(prefix="/admins", tags=["Admins"])


@router.post("/login", response_model=AdminTokenSchema)
def admin_login(
    data: AdminLoginSchema,
    admin_service: Annotated[AdminService, Depends(AdminService)],
):
    return admin_service.login(data)


@router.post("/refresh", response_model=AdminTokenSchema)
def admin_refresh_token(
    refresh_token: Annotated[str, Body(embed=True)],
    admin_service: Annotated[AdminService, Depends(AdminService)],
):
    admin_id = verify_refresh_token(refresh_token)
    if admin_id is None:
        raise UnauthorizedException("invalid or expired refresh token")

    admin = admin_service.get_by_id(admin_id)
    if not admin or not admin.is_active:
        raise UnauthorizedException("admin not found or inactive")

    return {
        "access_token": generate_access_token(admin.id),
        "refresh_token": generate_refresh_token(admin.id),
        "token_type": "bearer",
    }


@router.get("/me", response_model=AdminResponseSchema)
def get_admin_info(current_admin: Annotated[Admin, Depends(get_current_admin)]):
    return current_admin


@router.post("/change-password", status_code=status.HTTP_204_NO_CONTENT)
def admin_change_password(
    data: AdminChangePasswordSchema,
    current_admin: Annotated[Admin, Depends(get_current_admin)],
    admin_service: Annotated[AdminService, Depends(AdminService)],
):
    admin_service.change_password(current_admin, data)


@router.get(
    "/",
    dependencies=[Depends(get_current_super_admin)],
    response_model=PaginatedResponseSchema[AdminResponseSchema],
)
def get_all_admins(
    admin_service: Annotated[AdminService, Depends(AdminService)],
    pagination: Annotated[Pagination, Depends(Pagination)],
):
    return admin_service.get_all(pagination)


@router.post(
    "/",
    dependencies=[Depends(get_current_super_admin)],
    status_code=status.HTTP_201_CREATED,
    response_model=AdminResponseSchema,
)
def create_admin(
    data: CreateAdminSchema,
    admin_service: Annotated[AdminService, Depends(AdminService)],
):
    return admin_service.create(data)


@router.get(
    "/{admin_id}",
    dependencies=[Depends(get_current_super_admin)],
    response_model=AdminResponseSchema,
)
def get_admin_by_id(
    admin_id: Annotated[int, Path(gt=0)],
    admin_service: Annotated[AdminService, Depends(AdminService)],
):
    admin = admin_service.get_by_id(admin_id)
    if not admin:
        raise NotFoundException("admin not found")
    return admin


@router.patch(
    "/{admin_id}",
    dependencies=[Depends(get_current_super_admin)],
    response_model=AdminResponseSchema,
)
def patch_admin_by_id(
    admin_id: Annotated[int, Path(gt=0)],
    data: PatchAdminSchema,
    admin_service: Annotated[AdminService, Depends(AdminService)],
):
    admin = admin_service.patch(admin_id, data)
    if not admin:
        raise NotFoundException("admin not found")
    return admin


@router.delete(
    "/{admin_id}",
    dependencies=[Depends(get_current_super_admin)],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_admin_by_id(
    admin_id: Annotated[int, Path(gt=0)],
    admin_service: Annotated[AdminService, Depends(AdminService)],
    current_admin: Annotated[Admin, Depends(get_current_super_admin)],
):
    if current_admin.id == admin_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="you cannot delete yourself",
        )
    admin_service.delete(admin_id)
