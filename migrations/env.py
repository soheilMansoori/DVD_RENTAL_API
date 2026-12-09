from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

from app.actor.model import Actor  # noqa:  F401
from app.address.model import Address  # noqa:  F401
from app.admin.model import Admin  # noqa:  F401
from app.category.model import Category  # noqa:  F401
from app.city.model import City  # noqa:  F401
from app.core.config import get_settings
from app.core.database import Base
from app.country.model import Country  # noqa:  F401
from app.customer.model import Customer  # noqa:  F401
from app.film.model import Film  # noqa:  F401
from app.film_actor.model import FilmActor  # noqa:  F401
from app.film_category.model import FilmCategory  # noqa:  F401
from app.inventory.model import Inventory  # noqa:  F401
from app.language.model import Language  # noqa:  F401
from app.payment.model import Payment  # noqa:  F401
from app.rental.model import Rental  # noqa:  F401
from app.staff.model import Staff  # noqa:  F401
from app.store.model import Store  # noqa:  F401

config = context.config
settings = get_settings()
config.set_main_option("sqlalchemy.url", settings.DB_URL)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
