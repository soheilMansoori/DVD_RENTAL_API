from app.staff.model import Staff


def test_get_all_staffs_unauthorized(unauth_client):
    response = unauth_client.get("/staffs")
    assert response.status_code == 401


def test_create_staff_unauthorized(unauth_client, address, store):
    response = unauth_client.post(
        "/staffs",
        json={
            "first_name": "Soheil",
            "last_name": "Mansoori",
            "address_id": address.id,
            "email": "soheil@example.com",
            "store_id": store.id,
            "active": True,
            "username": "soheil",
            "password": "strongpassword123",
        },
    )
    assert response.status_code == 401


def test_get_staff_by_id_unauthorized(unauth_client, staff):
    response = unauth_client.get(f"/staffs/{staff.id}")
    assert response.status_code == 401


def test_update_staff_unauthorized(unauth_client, staff, address, store):
    response = unauth_client.put(
        f"/staffs/{staff.id}",
        json={
            "first_name": "Updated",
            "last_name": "Staff",
            "address_id": address.id,
            "email": "updated@example.com",
            "store_id": store.id,
            "active": False,
            "username": "updated_user",
            "password": "newpassword123",
        },
    )
    assert response.status_code == 401


def test_patch_staff_unauthorized(unauth_client, staff):
    response = unauth_client.patch(
        f"/staffs/{staff.id}",
        json={"first_name": "Patched"},
    )
    assert response.status_code == 401


def test_delete_staff_unauthorized(unauth_client, staff):
    response = unauth_client.delete(f"/staffs/{staff.id}")
    assert response.status_code == 401


def test_get_staff_rentals_unauthorized(unauth_client, staff):
    response = unauth_client.get(f"/staffs/{staff.id}/rentals")
    assert response.status_code == 401


def test_get_staff_payments_unauthorized(unauth_client, staff):
    response = unauth_client.get(f"/staffs/{staff.id}/payments")
    assert response.status_code == 401


def test_create_staff(client, address, store):
    response = client.post(
        "/staffs",
        json={
            "first_name": "Soheil",
            "last_name": "Mansoori",
            "address_id": address.id,
            "email": "soheil@example.com",
            "store_id": store.id,
            "active": True,
            "username": "soheil",
            "password": "strongpassword123",
        },
    )
    assert response.status_code == 201

    data = response.json()
    assert data["first_name"] == "Soheil"
    assert data["username"] == "soheil"
    assert "password" not in data


def test_create_staff_address_not_found(client, store):
    response = client.post(
        "/staffs",
        json={
            "first_name": "Soheil",
            "last_name": "Mansoori",
            "address_id": 9999,
            "email": "soheil2@example.com",
            "store_id": store.id,
            "active": True,
            "username": "soheil2",
            "password": "strongpassword123",
        },
    )
    assert response.status_code == 404


def test_create_staff_store_not_found(client, address):
    response = client.post(
        "/staffs",
        json={
            "first_name": "Soheil",
            "last_name": "Mansoori",
            "address_id": address.id,
            "email": "soheil3@example.com",
            "store_id": 9999,
            "active": True,
            "username": "soheil3",
            "password": "strongpassword123",
        },
    )
    assert response.status_code == 404


def test_create_staff_duplicate_username(client, staff, address, store):
    response = client.post(
        "/staffs",
        json={
            "first_name": "Another",
            "last_name": "User",
            "address_id": address.id,
            "email": "another@example.com",
            "store_id": store.id,
            "active": True,
            "username": staff.username,
            "password": "password123",
        },
    )
    assert response.status_code == 409


def test_get_all_staffs(client, staff):
    response = client.get("/staffs")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] >= 1
    assert len(data["items"]) >= 1


def test_get_staff_by_id(client, staff, address, store):
    response = client.get(f"/staffs/{staff.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == staff.id
    assert "first_name" in data
    assert "username" in data
    assert "password" not in data

    assert "address" in data
    assert data["address"] is not None
    assert data["address"]["id"] == address.id

    assert "store" in data
    assert data["store"] is not None
    assert data["store"]["id"] == store.id


def test_get_staff_not_found(client):
    response = client.get("/staffs/999")
    assert response.status_code == 404


def test_update_staff(client, staff, address, store):
    response = client.put(
        f"/staffs/{staff.id}",
        json={
            "first_name": "Updated",
            "last_name": "Staff",
            "address_id": address.id,
            "email": "updated@example.com",
            "store_id": store.id,
            "active": False,
            "username": "updated_user",
            "password": "newpassword123",
        },
    )
    assert response.status_code == 200
    assert response.json()["first_name"] == "Updated"
    assert response.json()["username"] == "updated_user"


def test_update_staff_not_found(client, address, store):
    response = client.put(
        "/staffs/999",
        json={
            "first_name": "Whatever",
            "last_name": "Whatever",
            "address_id": address.id,
            "email": "whatever@example.com",
            "store_id": store.id,
            "active": True,
            "username": "whatever",
            "password": "password123",
        },
    )
    assert response.status_code == 404


def test_patch_staff(client, staff):
    response = client.patch(
        f"/staffs/{staff.id}",
        json={"first_name": "Patched", "email": "patched@example.com"},
    )
    assert response.status_code == 200
    assert response.json()["first_name"] == "Patched"


def test_patch_staff_not_found(client):
    response = client.patch(
        "/staffs/999",
        json={"first_name": "whatever"},
    )
    assert response.status_code == 404


def test_delete_staff(client, address, store, db_session):
    response = client.post(
        "/staffs",
        json={
            "first_name": "ToDelete",
            "last_name": "Staff",
            "address_id": address.id,
            "email": "todelete@example.com",
            "store_id": store.id,
            "active": True,
            "username": "todelete_staff",
            "password": "password123",
        },
    )
    assert response.status_code == 201
    staff_id = response.json()["id"]

    response = client.delete(f"/staffs/{staff_id}")
    assert response.status_code == 204

    deleted = db_session.get(Staff, staff_id)
    assert deleted is None


def test_delete_staff_not_found(client):
    response = client.delete("/staffs/999")
    assert response.status_code == 404


def test_delete_staff_with_rentals(client, staff, rental, db_session):
    response = client.delete(f"/staffs/{staff.id}")
    assert response.status_code == 409
    assert db_session.get(Staff, staff.id) is not None


def test_delete_staff_with_payments(client, staff, payment, db_session):
    response = client.delete(f"/staffs/{staff.id}")
    assert response.status_code == 409
    assert db_session.get(Staff, staff.id) is not None


def test_get_staff_rentals(client, staff, rental):
    response = client.get(f"/staffs/{staff.id}/rentals")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["id"] == rental.id


def test_get_staff_rentals_empty(client, address, store):
    response = client.post(
        "/staffs",
        json={
            "first_name": "Empty",
            "last_name": "Staff",
            "address_id": address.id,
            "email": "empty@example.com",
            "store_id": store.id,
            "active": True,
            "username": "empty_staff",
            "password": "password123",
        },
    )
    staff_id = response.json()["id"]

    response = client.get(f"/staffs/{staff_id}/rentals")
    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_get_staff_rentals_not_found(client):
    response = client.get("/staffs/999/rentals")
    assert response.status_code == 404


def test_get_staff_payments(client, staff, payment):
    response = client.get(f"/staffs/{staff.id}/payments")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["id"] == payment.id


def test_get_staff_payments_empty(client, address, store):
    response = client.post(
        "/staffs",
        json={
            "first_name": "EmptyPay",
            "last_name": "Staff",
            "address_id": address.id,
            "email": "emptypay@example.com",
            "store_id": store.id,
            "active": True,
            "username": "emptypay_staff",
            "password": "password123",
        },
    )
    staff_id = response.json()["id"]

    response = client.get(f"/staffs/{staff_id}/payments")
    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_get_staff_payments_not_found(client):
    response = client.get("/staffs/999/payments")
    assert response.status_code == 404
