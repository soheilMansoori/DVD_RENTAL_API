import pytest

from app.address.model import Address
from app.store.model import Store


@pytest.fixture
def unused_address(db_session, city):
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


def test_get_all_stores_unauthorized(unauth_client):
    response = unauth_client.get("/stores")
    assert response.status_code == 401


def test_create_store_unauthorized(unauth_client, unused_address, staff):
    response = unauth_client.post(
        "/stores",
        json={
            "address_id": unused_address.id,
            "manager_staff_id": staff.id,
        },
    )
    assert response.status_code == 401


def test_get_store_by_id_unauthorized(unauth_client, store):
    response = unauth_client.get(f"/stores/{store.id}")
    assert response.status_code == 401


def test_update_store_unauthorized(unauth_client, store, address, staff):
    response = unauth_client.put(
        f"/stores/{store.id}",
        json={
            "address_id": address.id,
            "manager_staff_id": staff.id,
        },
    )
    assert response.status_code == 401


def test_patch_store_unauthorized(unauth_client, store, staff):
    response = unauth_client.patch(
        f"/stores/{store.id}",
        json={"manager_staff_id": staff.id},
    )
    assert response.status_code == 401


def test_delete_store_unauthorized(unauth_client, store):
    response = unauth_client.delete(f"/stores/{store.id}")
    assert response.status_code == 401


def test_get_store_staffs_unauthorized(unauth_client, store):
    response = unauth_client.get(f"/stores/{store.id}/staffs")
    assert response.status_code == 401


def test_get_store_customers_unauthorized(unauth_client, store):
    response = unauth_client.get(f"/stores/{store.id}/customers")
    assert response.status_code == 401


def test_get_store_inventories_unauthorized(unauth_client, store):
    response = unauth_client.get(f"/stores/{store.id}/inventories")
    assert response.status_code == 401


def test_create_store(client, staff, unused_address):
    response = client.post(
        "/stores",
        json={
            "address_id": unused_address.id,
            "manager_staff_id": staff.id,
        },
    )
    assert response.status_code == 201

    data = response.json()
    assert data["address_id"] == unused_address.id
    assert data["manager_staff_id"] == staff.id


def test_create_store_without_manager(client, unused_address):
    response = client.post(
        "/stores",
        json={"address_id": unused_address.id},
    )
    assert response.status_code == 201

    data = response.json()
    assert data["address_id"] == unused_address.id
    assert data["manager_staff_id"] is None


def test_create_store_address_not_found(client, staff):
    response = client.post(
        "/stores",
        json={
            "address_id": 9999,
            "manager_staff_id": staff.id,
        },
    )
    assert response.status_code == 404


def test_create_store_staff_not_found(client, unused_address):
    response = client.post(
        "/stores",
        json={
            "address_id": unused_address.id,
            "manager_staff_id": 9999,
        },
    )
    assert response.status_code == 404


def test_get_all_stores(client, store):
    response = client.get("/stores")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] >= 1
    assert len(data["items"]) >= 1


def test_get_store_by_id(client, store, address, staff):
    response = client.get(f"/stores/{store.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == store.id
    assert "address_id" in data
    assert "manager_staff_id" in data

    assert "address" in data
    assert data["address"] is not None
    assert data["address"]["id"] == address.id

    if data.get("manager_staff_id") is not None:
        assert "manager" in data or "manager_staff" in data
        manager = data.get("manager") or data.get("manager_staff")
        assert manager is not None
        assert manager["id"] == staff.id


def test_get_store_not_found(client):
    response = client.get("/stores/999")
    assert response.status_code == 404


def test_update_store(client, store, address, staff):
    response = client.put(
        f"/stores/{store.id}",
        json={
            "address_id": address.id,
            "manager_staff_id": staff.id,
        },
    )
    assert response.status_code == 200
    assert response.json()["manager_staff_id"] == staff.id


def test_update_store_not_found(client, unused_address, staff):
    response = client.put(
        "/stores/999",
        json={
            "address_id": unused_address.id,
            "manager_staff_id": staff.id,
        },
    )
    assert response.status_code == 404


def test_patch_store(client, store, staff):
    response = client.patch(
        f"/stores/{store.id}",
        json={"manager_staff_id": staff.id},
    )
    assert response.status_code == 200
    assert response.json()["manager_staff_id"] == staff.id


def test_patch_store_not_found(client):
    response = client.patch(
        "/stores/999",
        json={"manager_staff_id": 1},
    )
    assert response.status_code == 404


def test_delete_store(client, unused_address, db_session):
    response = client.post(
        "/stores",
        json={"address_id": unused_address.id},
    )
    assert response.status_code == 201
    store_id = response.json()["id"]

    response = client.delete(f"/stores/{store_id}")
    assert response.status_code == 204

    deleted = db_session.get(Store, store_id)
    assert deleted is None


def test_delete_store_not_found(client):
    response = client.delete("/stores/999")
    assert response.status_code == 404


def test_delete_store_with_staff(client, store, staff, db_session):
    response = client.delete(f"/stores/{store.id}")
    assert response.status_code == 409
    assert db_session.get(Store, store.id) is not None


def test_delete_store_with_customers(client, store, customer, db_session):
    response = client.delete(f"/stores/{store.id}")
    assert response.status_code == 409
    assert db_session.get(Store, store.id) is not None


def test_delete_store_with_inventory(client, store, inventory, db_session):
    response = client.delete(f"/stores/{store.id}")
    assert response.status_code == 409
    assert db_session.get(Store, store.id) is not None


def test_get_store_staffs(client, store, staff):
    response = client.get(f"/stores/{store.id}/staffs")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] >= 1
    assert len(data["items"]) >= 1


def test_get_store_staffs_not_found(client):
    response = client.get("/stores/999/staffs")
    assert response.status_code == 404


def test_get_store_customers(client, store, customer):
    response = client.get(f"/stores/{store.id}/customers")
    assert response.status_code == 200
    assert response.json()["total"] >= 1


def test_get_store_customers_not_found(client):
    response = client.get("/stores/999/customers")
    assert response.status_code == 404


def test_get_store_inventories(client, store, inventory):
    response = client.get(f"/stores/{store.id}/inventories")
    assert response.status_code == 200
    assert response.json()["total"] >= 1


def test_get_store_inventories_not_found(client):
    response = client.get("/stores/999/inventories")
    assert response.status_code == 404
