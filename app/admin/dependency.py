from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials

from app.core.exceptions import ForbiddenException, UnauthorizedException
from app.core.security import security, verify_access_token

from .model import Admin
from .service import AdminService


def get_current_admin(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
    admin_service: Annotated[AdminService, Depends(AdminService)],
) -> Admin:
    admin_id = verify_access_token(credentials.credentials)
    if admin_id is None:
        raise UnauthorizedException(detail="invalid or expired access token")

    admin = admin_service.get_by_id(admin_id)

    if not admin:
        raise UnauthorizedException(detail="admin not found")

    return admin


def get_current_super_admin(
    current_admin: Annotated[Admin, Depends(get_current_admin)],
) -> Admin:
    if not current_admin.is_super_admin:
        raise ForbiddenException(detail="super admin privileges required")
    return current_admin
