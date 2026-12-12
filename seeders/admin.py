from sqlalchemy.exc import SQLAlchemyError

from app.admin.model import Admin
from app.core.config import get_settings
from app.core.security import hash_password


def seed_admins(db, faker):
    try:
        settings = get_settings()
        data = [
            Admin(
                email=faker.unique.email(),
                username=faker.unique.user_name()[:50],
                password=hash_password("password123"),
                is_active=True,
                is_super_admin=False,
                created_at=faker.date_time(),
                updated_at=faker.date_time(),
            )
            for _ in range(5)
        ]

        first_super_admin = Admin(
            email=settings.FIRST_SUPER_ADMIN_EMAIL,
            username=settings.FIRST_SUPER_ADMIN_USERNAME,
            password=hash_password(settings.FIRST_SUPER_ADMIN_PASSWORD),
            is_active=True,
            is_super_admin=True,
        )
        data.append(first_super_admin)

        db.add_all(data)
        db.commit()
        print("seed admins successfully")

    except SQLAlchemyError as error:
        print("seed admins error ->", error)
