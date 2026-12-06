from app.category.model import Category


def test_get_all_categories(unauth_client, category):
    response = unauth_client.get("/categories")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1


def test_get_category_by_id(unauth_client, category):
    response = unauth_client.get(f"/categories/{category.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == category.id
    assert "name" in data


def test_get_category_not_found(unauth_client):
    response = unauth_client.get("/categories/999")
    assert response.status_code == 404


def test_get_category_films(unauth_client, category, film, film_category):
    response = unauth_client.get(f"/categories/{category.id}/films")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["id"] == film.id


def test_get_category_films_empty(unauth_client, category):
    response = unauth_client.get(f"/categories/{category.id}/films")
    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_get_category_films_not_found(unauth_client):
    response = unauth_client.get("/categories/999/films")
    assert response.status_code == 404


def test_create_category(client):
    response = client.post(
        "/categories",
        json={"name": "Action"},
    )
    assert response.status_code == 201

    data = response.json()
    assert data["name"] == "Action"
    assert "id" in data


def test_create_category_unauthorized(unauth_client):
    response = unauth_client.post(
        "/categories",
        json={"name": "Action"},
    )
    assert response.status_code == 401


def test_delete_category(client, category, db_session):
    response = client.delete(f"/categories/{category.id}")
    assert response.status_code == 204

    deleted = db_session.get(Category, category.id)
    assert deleted is None


def test_delete_category_unauthorized(unauth_client, category):
    response = unauth_client.delete(f"/categories/{category.id}")
    assert response.status_code == 401


def test_delete_category_not_found(client):
    response = client.delete("/categories/999")
    assert response.status_code == 404
