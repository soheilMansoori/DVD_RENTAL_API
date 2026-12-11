from sqlalchemy.exc import SQLAlchemyError

from app.payment.model import Payment


def seed_payments(db, faker):
    try:
        data = [
            Payment(
                customer_id=faker.random_int(min=1, max=100),
                staff_id=faker.random_int(min=1, max=100),
                rental_id=faker.random_int(min=1, max=100),
                amount=round(
                    faker.pyfloat(min_value=1, max_value=20, right_digits=2), 2
                ),
                payment_date=faker.date_time(),
                created_at=faker.date_time(),
                updated_at=faker.date_time(),
            )
            for _ in range(100)
        ]

        db.add_all(data)
        db.commit()
        print("seed payments successfully")

    except SQLAlchemyError as error:
        print("seed payments error ->", error)
