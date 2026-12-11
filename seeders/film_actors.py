from sqlalchemy.exc import SQLAlchemyError

from app.film_actor.model import FilmActor


def seed_film_actors(db, faker):
    try:
        pairs = set()
        data = []

        while len(data) < 100:
            actor_id = faker.random_int(min=1, max=100)
            film_id = faker.random_int(min=1, max=100)
            pair = (actor_id, film_id)

            if pair in pairs:
                continue

            pairs.add(pair)
            data.append(
                FilmActor(
                    actor_id=actor_id,
                    film_id=film_id,
                    created_at=faker.date_time(),
                    updated_at=faker.date_time(),
                )
            )

        db.add_all(data)
        db.commit()
        print("seed film_actors successfully")

    except SQLAlchemyError as error:
        db.rollback()
        print("seed film_actors error ->", error)
