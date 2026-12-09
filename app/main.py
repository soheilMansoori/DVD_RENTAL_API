from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi_offline import FastAPIOffline
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.sql import text

from app.actor.router import router as actor_router
from app.address.router import router as address_router
from app.admin.model import Admin
from app.admin.router import router as admin_router
from app.category.router import router as category_router
from app.city.router import router as city_router
from app.core.config import get_settings
from app.core.database import SessionLocal, engine
from app.core.security import hash_password
from app.country.router import router as country_router
from app.customer.router import router as customer_router
from app.film.router import router as film_router
from app.film_actor.router import router as film_actor_router
from app.film_category.router import router as film_category_router
from app.inventory.router import router as inventory_router
from app.language.router import router as language_router
from app.payment.router import router as payment_router
from app.rental.router import router as rental_router
from app.staff.router import router as staff_router
from app.store.router import router as store_router


def is_database_ready() -> bool:
    """check if the database is reachable."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except SQLAlchemyError:
        return False


def first_admin() -> Admin:
    """create the first super admin if it does not exist."""
    db = SessionLocal()
    settings = get_settings()

    try:
        existing_admin = db.query(Admin).filter(Admin.is_super_admin.is_(True)).first()

        if existing_admin:
            return existing_admin

        admin = Admin(
            email=settings.FIRST_SUPER_ADMIN_EMAIL,
            username=settings.FIRST_SUPER_ADMIN_USERNAME,
            password=hash_password(settings.FIRST_SUPER_ADMIN_PASSWORD),
            is_active=True,
            is_super_admin=True,
        )

        db.add(admin)
        db.commit()
        db.refresh(admin)
        return admin

    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):

    if not is_database_ready():
        raise RuntimeError("cannot start application: database is unavailable")

    if not first_admin():
        raise RuntimeError("cannot start application: cant create first admin")

    yield

    engine.dispose()


description = """
## DVD Rental API

RESTful API for a DVD Rental system built for learning FastAPI.

### Features
- Full CRUD + nested relationship endpoints
- Pagination & Filtering
- JWT auth (access + refresh tokens)
- Admin / Super Admin role protection
- Delete protection for related data

### Auth
- `POST /admins/login` → get tokens
- Send header: `Authorization: Bearer <access_token>`
- Protected routes require an active admin

### Stack
FastAPI · SQLAlchemy · PostgreSQL · Alembic · Pydantic · python-jose · passlib

### Author
**Soheil Mansoori**
"""

app = FastAPIOffline(
    title="DVD Rental API",
    description=description,
    version="1.0.0",
    contact={
        "name": "soheil mansoori",
        "email": "soheil.mansoori.dev@gmail.com",
    },
    lifespan=lifespan,
)


@app.get("/", tags=["System"])
def welcome_message():
    return {"message": "welcome to DVD Rental API"}


@app.get("/health", tags=["System"])
def check_server_health() -> bool:
    return True


# routes
app.include_router(admin_router)
app.include_router(actor_router)
app.include_router(address_router)
app.include_router(category_router)
app.include_router(city_router)
app.include_router(country_router)
app.include_router(customer_router)
app.include_router(film_router)
app.include_router(film_actor_router)
app.include_router(film_category_router)
app.include_router(inventory_router)
app.include_router(language_router)
app.include_router(payment_router)
app.include_router(rental_router)
app.include_router(staff_router)
app.include_router(store_router)
