import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.actor.model import Actor
from app.address.model import Address
from app.admin.model import Admin
from app.category.model import Category
from app.city.model import City
from app.core.database import Base
from app.core.dependencies import get_db
from app.core.security import (
    generate_access_token,
    generate_refresh_token,
    hash_password,
)
from app.country.model import Country
from app.customer.model import Customer
from app.film.model import Film
from app.film_actor.model import FilmActor
from app.film_category.model import FilmCategory
from app.inventory.model import Inventory
from app.language.model import Language
from app.main import app
from app.payment.model import Payment
from app.rental.model import Rental
from app.staff.model import Staff
from app.store.model import Store

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
SUPER_ADMIN_HASH = hash_password("superpass123")
NORMAL_ADMIN_HASH = hash_password("adminpass123")


@pytest.fixture(scope="session")
def engine():
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL,
        connect_args={"check_same_thread": False},
    )
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


@pytest.fixture(scope="function")
def db_session(engine):
    connection = engine.connect()
    transaction = connection.begin()
    Session = sessionmaker(bind=connection, autocommit=False, autoflush=False)
    session = Session()

    yield session

    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture(scope="function")
def unauth_client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def client(unauth_client, normal_admin_tokens):
    token = normal_admin_tokens["access_token"]
    unauth_client.headers["Authorization"] = f"Bearer {token}"
    yield unauth_client
    unauth_client.headers.pop("Authorization", None)


@pytest.fixture(scope="function")
def super_client(unauth_client, super_admin_tokens):
    token = super_admin_tokens["access_token"]
    unauth_client.headers["Authorization"] = f"Bearer {token}"
    yield unauth_client
    unauth_client.headers.pop("Authorization", None)


# ---------- useful fixtures ----------
@pytest.fixture
def actor(db_session):
    """create one actor and return it"""

    actor = Actor(first_name="soheil", last_name="mansoori")
    db_session.add(actor)
    db_session.commit()
    db_session.refresh(actor)

    return actor


@pytest.fixture
def country(db_session):
    """create one country and return it"""
    country = Country(country="iran")
    db_session.add(country)
    db_session.commit()
    db_session.refresh(country)

    return country


@pytest.fixture
def city(db_session, country):
    """create one city and return it"""
    city = City(city="karaj", country_id=country.id)
    db_session.add(city)
    db_session.commit()
    db_session.refresh(city)

    return city


@pytest.fixture
def address(db_session, city):
    """create one address and return it"""
    address = Address(
        address="gohardasht street 9",
        district="karaj center",
        phone="09121234567",
        city_id=city.id,
        address2="building number 12 floor 3",
        postal_code="31456",
    )
    db_session.add(address)
    db_session.commit()
    db_session.refresh(address)

    return address


@pytest.fixture
def category(db_session):
    """create one category and return it"""
    category = Category(name="action")
    db_session.add(category)
    db_session.commit()
    db_session.refresh(category)

    return category


@pytest.fixture
def store_and_staff(db_session, address):
    store = Store(manager_staff_id=None, address_id=address.id)
    db_session.add(store)
    db_session.commit()
    db_session.refresh(store)

    staff = Staff(
        first_name="soheil",
        last_name="mansoori",
        address_id=address.id,
        email="soheil@gmail.com",
        store_id=store.id,
        active=True,
        username="soheil_dev",
        password="hashed_password",
    )
    db_session.add(staff)
    db_session.commit()
    db_session.refresh(staff)

    store.manager_staff_id = staff.id
    db_session.commit()
    db_session.refresh(store)

    return {"store": store, "staff": staff}


@pytest.fixture
def store(store_and_staff):
    """create one store and return it"""
    return store_and_staff["store"]


@pytest.fixture
def staff(store_and_staff):
    """create one staff and return it"""
    return store_and_staff["staff"]


@pytest.fixture
def customer(db_session, store, address):
    """create one customer and return it"""
    customer = Customer(
        first_name="soheil",
        last_name="mansoori",
        email="soheil@gmail.com",
        store_id=store.id,
        address_id=address.id,
        active=True,
    )
    db_session.add(customer)
    db_session.commit()
    db_session.refresh(customer)

    return customer


@pytest.fixture
def language(db_session):
    """create one language and return it"""
    language = Language(name="english")
    db_session.add(language)
    db_session.commit()
    db_session.refresh(language)

    return language


@pytest.fixture
def film(db_session, language):
    """create one film and return it"""
    film = Film(
        title="breaking bad",
        description="HBO film",
        release_year=2008,
        language_id=language.id,
        rental_duration=3,
        rental_rate=4.99,
        length=136,
        replacement_cost=19.99,
    )
    db_session.add(film)
    db_session.commit()
    db_session.refresh(film)

    return film


@pytest.fixture
def film_actor(db_session, film, actor):
    relation = FilmActor(film_id=film.id, actor_id=actor.id)
    db_session.add(relation)
    db_session.commit()
    db_session.refresh(relation)

    return relation


@pytest.fixture
def film_category(db_session, film, category):
    """create the relation between film and category"""
    relation = FilmCategory(
        film_id=film.id,
        category_id=category.id,
    )
    db_session.add(relation)
    db_session.commit()
    db_session.refresh(relation)

    return relation


@pytest.fixture
def inventory(db_session, film, store):
    """create one inventory and return it"""
    inventory = Inventory(film_id=film.id, store_id=store.id)
    db_session.add(inventory)
    db_session.commit()
    db_session.refresh(inventory)

    return inventory


@pytest.fixture
def rental(db_session, inventory, customer, staff):
    """create one rental and return it"""
    rental = Rental(
        inventory_id=inventory.id, customer_id=customer.id, staff_id=staff.id
    )

    db_session.add(rental)
    db_session.commit()
    db_session.refresh(rental)

    return rental


@pytest.fixture
def payment(db_session, customer, staff, rental):
    """create one payment and return it"""
    payment = Payment(
        customer_id=customer.id,
        staff_id=staff.id,
        rental_id=rental.id,
        amount="4.99",
    )
    db_session.add(payment)
    db_session.commit()
    db_session.refresh(payment)

    return payment


@pytest.fixture
def super_admin(db_session):
    admin = Admin(
        email="super@example.com",
        username="superadmin",
        password=SUPER_ADMIN_HASH,
        is_active=True,
        is_super_admin=True,
    )
    db_session.add(admin)
    db_session.commit()
    db_session.refresh(admin)
    return admin


@pytest.fixture
def normal_admin(db_session):
    admin = Admin(
        email="admin@example.com",
        username="normaladmin",
        password=NORMAL_ADMIN_HASH,
        is_active=True,
        is_super_admin=False,
    )
    db_session.add(admin)
    db_session.commit()
    db_session.refresh(admin)
    return admin


@pytest.fixture
def super_admin_tokens(super_admin):
    return {
        "access_token": generate_access_token(super_admin.id),
        "refresh_token": generate_refresh_token(super_admin.id),
    }


@pytest.fixture
def normal_admin_tokens(normal_admin):
    return {
        "access_token": generate_access_token(normal_admin.id),
        "refresh_token": generate_refresh_token(normal_admin.id),
    }
