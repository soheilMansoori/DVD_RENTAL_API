from app.customer.model import Customer


def test_get_all_customers_unauthorized(unauth_client):
    response = unauth_client.get("/customers")
    assert response.status_code == 401


def test_create_customer_unauthorized(unauth_client, address, store):
    response = unauth_client.post(
        "/customers",
        json={
            "first_name": "Soheil",
            "last_name": "Mansoori",
            "email": "soheil@example.com",
            "address_id": address.id,
            "store_id": store.id,
            "active": True,
        },
    )
    assert response.status_code == 401


def test_get_customer_by_id_unauthorized(unauth_client, customer):
    response = unauth_client.get(f"/customers/{customer.id}")
    assert response.status_code == 401


def test_update_customer_unauthorized(unauth_client, customer, address, store):
    response = unauth_client.put(
        f"/customers/{customer.id}",
        json={
            "first_name": "Updated",
            "last_name": "Customer",
            "email": "updated@example.com",
            "address_id": address.id,
            "store_id": store.id,
            "active": False,
        },
    )
    assert response.status_code == 401


def test_patch_customer_unauthorized(unauth_client, customer):
    response = unauth_client.patch(
        f"/customers/{customer.id}",
        json={"first_name": "Patched"},
    )
    assert response.status_code == 401


def test_delete_customer_unauthorized(unauth_client, customer):
    response = unauth_client.delete(f"/customers/{customer.id}")
    assert response.status_code == 401


def test_get_customer_rentals_unauthorized(unauth_client, customer):
    response = unauth_client.get(f"/customers/{customer.id}/rentals")
    assert response.status_code == 401


def test_get_customer_payments_unauthorized(unauth_client, customer):
    response = unauth_client.get(f"/customers/{customer.id}/payments")
    assert response.status_code == 401


def test_create_customer(client, address, store):
    response = client.post(
        "/customers",
        json={
            "first_name": "Soheil",
            "last_name": "Mansoori",
            "email": "soheil@example.com",
            "address_id": address.id,
            "store_id": store.id,
            "active": True,
        },
    )
    assert response.status_code == 201

    data = response.json()
    assert data["first_name"] == "Soheil"
    assert data["email"] == "soheil@example.com"
    assert data["address_id"] == address.id
    assert data["store_id"] == store.id


def test_create_customer_address_not_found(client, store):
    response = client.post(
        "/customers",
        json={
            "first_name": "Soheil",
            "last_name": "Mansoori",
            "email": "soheil2@example.com",
            "address_id": 9999,
            "store_id": store.id,
            "active": True,
        },
    )
    assert response.status_code == 404


def test_create_customer_store_not_found(client, address):
    response = client.post(
        "/customers",
        json={
            "first_name": "Soheil",
            "last_name": "Mansoori",
            "email": "soheil3@example.com",
            "address_id": address.id,
            "store_id": 9999,
            "active": True,
        },
    )
    assert response.status_code == 404


def test_create_customer_duplicate_email(client, customer, address, store):
    response = client.post(
        "/customers",
        json={
            "first_name": "Another",
            "last_name": "User",
            "email": customer.email,
            "address_id": address.id,
            "store_id": store.id,
            "active": True,
        },
    )
    assert response.status_code == 409


def test_get_all_customers(client, customer):
    response = client.get("/customers")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1


def test_get_customer_by_id(client, customer):
    response = client.get(f"/customers/{customer.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == customer.id
    assert "address" in data
    assert "store" in data


def test_get_customer_not_found(client):
    response = client.get("/customers/999")
    assert response.status_code == 404


def test_update_customer(client, customer, address, store):
    response = client.put(
        f"/customers/{customer.id}",
        json={
            "first_name": "Updated",
            "last_name": "Customer",
            "email": "updated@example.com",
            "address_id": address.id,
            "store_id": store.id,
            "active": False,
        },
    )
    assert response.status_code == 200
    assert response.json()["first_name"] == "Updated"
    assert response.json()["active"] is False


def test_update_customer_not_found(client, address, store):
    response = client.put(
        "/customers/999",
        json={
            "first_name": "Whatever",
            "last_name": "Whatever",
            "email": "whatever@example.com",
            "address_id": address.id,
            "store_id": store.id,
            "active": True,
        },
    )
    assert response.status_code == 404


def test_patch_customer(client, customer):
    response = client.patch(
        f"/customers/{customer.id}",
        json={"first_name": "Patched", "email": "patched@example.com"},
    )
    assert response.status_code == 200
    assert response.json()["first_name"] == "Patched"


def test_patch_customer_not_found(client):
    response = client.patch(
        "/customers/999",
        json={"first_name": "whatever"},
    )
    assert response.status_code == 404


def test_delete_customer(client, customer, db_session):
    response = client.delete(f"/customers/{customer.id}")
    assert response.status_code == 204

    deleted = db_session.get(Customer, customer.id)
    assert deleted is None


def test_delete_customer_not_found(client):
    response = client.delete("/customers/999")
    assert response.status_code == 404


def test_delete_customer_with_rentals(client, customer, rental, db_session):
    response = client.delete(f"/customers/{customer.id}")
    assert response.status_code == 409

    existing = db_session.get(Customer, customer.id)
    assert existing is not None


def test_delete_customer_with_payments(client, customer, payment, db_session):
    response = client.delete(f"/customers/{customer.id}")
    assert response.status_code == 409

    existing = db_session.get(Customer, customer.id)
    assert existing is not None


def test_get_customer_rentals(client, customer, rental):
    response = client.get(f"/customers/{customer.id}/rentals")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["id"] == rental.id


def test_get_customer_rentals_empty(client, customer):
    response = client.get(f"/customers/{customer.id}/rentals")
    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_get_customer_rentals_not_found(client):
    response = client.get("/customers/999/rentals")
    assert response.status_code == 404


def test_get_customer_payments(client, customer, payment):
    response = client.get(f"/customers/{customer.id}/payments")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["id"] == payment.id


def test_get_customer_payments_empty(client, customer):
    response = client.get(f"/customers/{customer.id}/payments")
    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_get_customer_payments_not_found(client):
    response = client.get("/customers/999/payments")
    assert response.status_code == 404
