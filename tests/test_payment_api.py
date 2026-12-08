from app.payment.model import Payment


def test_get_all_payments_unauthorized(unauth_client):
    response = unauth_client.get("/payments")
    assert response.status_code == 401


def test_create_payment_unauthorized(unauth_client, customer, staff, rental):
    response = unauth_client.post(
        "/payments",
        json={
            "customer_id": customer.id,
            "staff_id": staff.id,
            "rental_id": rental.id,
            "amount": "4.99",
        },
    )
    assert response.status_code == 401


def test_get_payment_by_id_unauthorized(unauth_client, payment):
    response = unauth_client.get(f"/payments/{payment.id}")
    assert response.status_code == 401


def test_update_payment_unauthorized(unauth_client, payment, customer, staff, rental):
    response = unauth_client.put(
        f"/payments/{payment.id}",
        json={
            "customer_id": customer.id,
            "staff_id": staff.id,
            "rental_id": rental.id,
            "amount": "9.99",
        },
    )
    assert response.status_code == 401


def test_patch_payment_unauthorized(unauth_client, payment):
    response = unauth_client.patch(
        f"/payments/{payment.id}",
        json={"amount": "7.50"},
    )
    assert response.status_code == 401


def test_delete_payment_unauthorized(unauth_client, payment):
    response = unauth_client.delete(f"/payments/{payment.id}")
    assert response.status_code == 401


def test_create_payment(client, customer, staff, rental):
    response = client.post(
        "/payments",
        json={
            "customer_id": customer.id,
            "staff_id": staff.id,
            "rental_id": rental.id,
            "amount": "4.99",
        },
    )
    assert response.status_code == 201

    data = response.json()
    assert data["customer_id"] == customer.id
    assert data["staff_id"] == staff.id
    assert data["rental_id"] == rental.id
    assert data["amount"] == "4.99"
    assert "payment_date" in data


def test_create_payment_customer_not_found(client, staff, rental):
    response = client.post(
        "/payments",
        json={
            "customer_id": 9999,
            "staff_id": staff.id,
            "rental_id": rental.id,
            "amount": "4.99",
        },
    )
    assert response.status_code == 404


def test_create_payment_staff_not_found(client, customer, rental):
    response = client.post(
        "/payments",
        json={
            "customer_id": customer.id,
            "staff_id": 9999,
            "rental_id": rental.id,
            "amount": "4.99",
        },
    )
    assert response.status_code == 404


def test_create_payment_rental_not_found(client, customer, staff):
    response = client.post(
        "/payments",
        json={
            "customer_id": customer.id,
            "staff_id": staff.id,
            "rental_id": 9999,
            "amount": "4.99",
        },
    )
    assert response.status_code == 404


def test_get_all_payments(client, payment):
    response = client.get("/payments")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1


def test_get_payment_by_id(client, payment, customer, staff, rental):
    response = client.get(f"/payments/{payment.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == payment.id
    assert data["customer_id"] == customer.id
    assert data["staff_id"] == staff.id
    assert data["rental_id"] == rental.id
    assert "amount" in data
    assert "payment_date" in data

    assert "customer" in data
    assert data["customer"] is not None
    assert data["customer"]["id"] == customer.id

    assert "staff" in data
    assert data["staff"] is not None
    assert data["staff"]["id"] == staff.id

    assert "rental" in data
    assert data["rental"] is not None
    assert data["rental"]["id"] == rental.id


def test_get_payment_not_found(client):
    response = client.get("/payments/999")
    assert response.status_code == 404


def test_update_payment(client, payment, customer, staff, rental):
    response = client.put(
        f"/payments/{payment.id}",
        json={
            "customer_id": customer.id,
            "staff_id": staff.id,
            "rental_id": rental.id,
            "amount": "9.99",
        },
    )
    assert response.status_code == 200
    assert response.json()["amount"] == "9.99"


def test_update_payment_not_found(client, customer, staff, rental):
    response = client.put(
        "/payments/999",
        json={
            "customer_id": customer.id,
            "staff_id": staff.id,
            "rental_id": rental.id,
            "amount": "9.99",
        },
    )
    assert response.status_code == 404


def test_patch_payment(client, payment):
    response = client.patch(
        f"/payments/{payment.id}",
        json={"amount": "7.50"},
    )
    assert response.status_code == 200
    assert response.json()["amount"] == "7.50"


def test_patch_payment_not_found(client):
    response = client.patch(
        "/payments/999",
        json={"amount": "7.50"},
    )
    assert response.status_code == 404


def test_delete_payment(client, payment, db_session):
    response = client.delete(f"/payments/{payment.id}")
    assert response.status_code == 204

    deleted = db_session.get(Payment, payment.id)
    assert deleted is None


def test_delete_payment_not_found(client):
    response = client.delete("/payments/999")
    assert response.status_code == 404
