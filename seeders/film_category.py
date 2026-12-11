from sqlalchemy.exc import SQLAlchemyError

from app.film_category.model import FilmCategory


def seed_film_categories(db, faker):
    try:
        pairs = set()
        data = []

        while len(data) < 100:
            film_id = faker.random_int(min=1, max=100)
            category_id = faker.random_int(min=1, max=100)
            pair = (film_id, category_id)

            if pair in pairs:
                continue

            pairs.add(pair)
            data.append(
                FilmCategory(
                    film_id=film_id,
                    category_id=category_id,
                    created_at=faker.date_time(),
                    updated_at=faker.date_time(),
                )
            )

        db.add_all(data)
        db.commit()
        print("seed film_categories successfully")

    except SQLAlchemyError as error:
        db.rollback()
        print("seed film_categories error ->", error)
