from app.country.model import Country


def test_get_all_countries(unauth_client, country):
    response = unauth_client.get("/countries")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1


def test_get_country_by_id(unauth_client, country):
    response = unauth_client.get(f"/countries/{country.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == country.id
    assert "country" in data


def test_get_country_not_found(unauth_client):
    response = unauth_client.get("/countries/999")
    assert response.status_code == 404


def test_get_country_cities(unauth_client, country, city):
    response = unauth_client.get(f"/countries/{country.id}/cities")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["id"] == city.id


def test_get_country_cities_empty(unauth_client, country):
    response = unauth_client.get(f"/countries/{country.id}/cities")
    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_get_country_cities_not_found(unauth_client):
    response = unauth_client.get("/countries/999/cities")
    assert response.status_code == 404


def test_create_country(client):
    response = client.post(
        "/countries",
        json={"country": "Iran"},
    )
    assert response.status_code == 201

    data = response.json()
    assert data["country"] == "Iran"
    assert "id" in data


def test_create_country_unauthorized(unauth_client):
    response = unauth_client.post(
        "/countries",
        json={"country": "Iran"},
    )
    assert response.status_code == 401


def test_create_country_duplicate(client, country):
    response = client.post(
        "/countries",
        json={"country": country.country},
    )
    assert response.status_code == 409


def test_delete_country(client, country, db_session):
    response = client.delete(f"/countries/{country.id}")
    assert response.status_code == 204

    deleted = db_session.get(Country, country.id)
    assert deleted is None


def test_delete_country_unauthorized(unauth_client, country):
    response = unauth_client.delete(f"/countries/{country.id}")
    assert response.status_code == 401


def test_delete_country_not_found(client):
    response = client.delete("/countries/999")
    assert response.status_code == 404


def test_delete_country_with_cities(client, country, city, db_session):
    response = client.delete(f"/countries/{country.id}")
    assert response.status_code == 409

    existing = db_session.get(Country, country.id)
    assert existing is not None
