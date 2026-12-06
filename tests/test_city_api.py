from app.city.model import City


def test_get_all_cities(unauth_client, city):
    response = unauth_client.get("/cities")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1


def test_get_city_by_id(unauth_client, city):
    response = unauth_client.get(f"/cities/{city.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == city.id
    assert "city" in data
    assert "country_id" in data
    assert "country" in data


def test_get_city_not_found(unauth_client):
    response = unauth_client.get("/cities/999")
    assert response.status_code == 404


def test_create_city(client, country):
    response = client.post(
        "/cities",
        json={"city": "Karaj", "country_id": country.id},
    )
    assert response.status_code == 201

    data = response.json()
    assert data["city"] == "Karaj"
    assert data["country_id"] == country.id


def test_create_city_unauthorized(unauth_client, country):
    response = unauth_client.post(
        "/cities",
        json={"city": "Karaj", "country_id": country.id},
    )
    assert response.status_code == 401


def test_create_city_country_not_found(client):
    response = client.post(
        "/cities",
        json={"city": "Karaj", "country_id": 9999},
    )
    assert response.status_code == 404


def test_create_city_duplicate(client, country, city):
    response = client.post(
        "/cities",
        json={"city": city.city, "country_id": country.id},
    )
    assert response.status_code == 409


def test_delete_city(client, city, db_session):
    response = client.delete(f"/cities/{city.id}")
    assert response.status_code == 204

    deleted = db_session.get(City, city.id)
    assert deleted is None


def test_delete_city_unauthorized(unauth_client, city):
    response = unauth_client.delete(f"/cities/{city.id}")
    assert response.status_code == 401


def test_delete_city_not_found(client):
    response = client.delete("/cities/999")
    assert response.status_code == 404


def test_delete_city_with_addresses(client, city, address, db_session):
    response = client.delete(f"/cities/{city.id}")
    assert response.status_code == 409

    existing = db_session.get(City, city.id)
    assert existing is not None


def test_get_city_addresses(client, city, address):
    response = client.get(f"/cities/{city.id}/addresses")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["id"] == address.id


def test_get_city_addresses_unauthorized(unauth_client, city):
    response = unauth_client.get(f"/cities/{city.id}/addresses")
    assert response.status_code == 401


def test_get_city_addresses_empty(client, city):
    response = client.get(f"/cities/{city.id}/addresses")
    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_get_city_addresses_not_found(client):
    response = client.get("/cities/999/addresses")
    assert response.status_code == 404
