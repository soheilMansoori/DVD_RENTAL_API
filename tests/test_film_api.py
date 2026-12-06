from app.film.model import Film


def test_get_all_films(unauth_client, film):
    response = unauth_client.get("/films")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1


def test_get_film_by_id(unauth_client, film, language):
    response = unauth_client.get(f"/films/{film.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == film.id
    assert "title" in data
    assert "language_id" in data

    assert "language" in data
    assert data["language"] is not None
    assert data["language"]["id"] == language.id
    assert "name" in data["language"]


def test_get_film_not_found(unauth_client):
    response = unauth_client.get("/films/999")
    assert response.status_code == 404


def test_create_film(client, language):
    response = client.post(
        "/films",
        json={
            "title": "The Matrix",
            "description": "A computer hacker learns about the true nature of reality",
            "release_year": 1999,
            "language_id": language.id,
            "rental_duration": 3,
            "rental_rate": 4.99,
            "length": 136,
            "replacement_cost": 19.99,
            "rating": "R",
        },
    )
    assert response.status_code == 201

    data = response.json()
    assert data["title"] == "The Matrix"
    assert data["language_id"] == language.id


def test_create_film_unauthorized(unauth_client, language):
    response = unauth_client.post(
        "/films",
        json={
            "title": "The Matrix",
            "description": "A computer hacker learns about the true nature of reality",
            "release_year": 1999,
            "language_id": language.id,
            "rental_duration": 3,
            "rental_rate": 4.99,
            "length": 136,
            "replacement_cost": 19.99,
            "rating": "R",
        },
    )
    assert response.status_code == 401


def test_create_film_language_not_found(client):
    response = client.post(
        "/films",
        json={
            "title": "The Matrix",
            "description": "A computer hacker learns about the true nature of reality",
            "release_year": 1999,
            "language_id": 9999,
            "rental_duration": 3,
            "rental_rate": 4.99,
            "length": 136,
            "replacement_cost": 19.99,
            "rating": "R",
        },
    )
    assert response.status_code == 404


def test_update_film(client, film, language):
    response = client.put(
        f"/films/{film.id}",
        json={
            "title": "The Matrix Reloaded",
            "description": "Neo continues the fight",
            "release_year": 2003,
            "language_id": language.id,
            "rental_duration": 5,
            "rental_rate": 5.99,
            "length": 138,
            "replacement_cost": 24.99,
            "rating": "R",
        },
    )
    assert response.status_code == 200
    assert response.json()["title"] == "The Matrix Reloaded"


def test_update_film_unauthorized(unauth_client, film, language):
    response = unauth_client.put(
        f"/films/{film.id}",
        json={
            "title": "Whatever",
            "description": "Some description",
            "release_year": 2000,
            "language_id": language.id,
            "rental_duration": 3,
            "rental_rate": 4.99,
            "length": 120,
            "replacement_cost": 19.99,
            "rating": "PG",
        },
    )
    assert response.status_code == 401


def test_update_film_not_found(client, language):
    response = client.put(
        "/films/999",
        json={
            "title": "Whatever",
            "description": "Some description",
            "release_year": 2000,
            "language_id": language.id,
            "rental_duration": 3,
            "rental_rate": 4.99,
            "length": 120,
            "replacement_cost": 19.99,
            "rating": "PG",
        },
    )
    assert response.status_code == 404


def test_patch_film(client, film):
    response = client.patch(
        f"/films/{film.id}",
        json={"title": "Patched Film Title", "rental_rate": 3.99},
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Patched Film Title"


def test_patch_film_unauthorized(unauth_client, film):
    response = unauth_client.patch(
        f"/films/{film.id}",
        json={"title": "whatever"},
    )
    assert response.status_code == 401


def test_patch_film_not_found(client):
    response = client.patch(
        "/films/999",
        json={"title": "whatever"},
    )
    assert response.status_code == 404


def test_delete_film(client, film, db_session):
    response = client.delete(f"/films/{film.id}")
    assert response.status_code == 204

    deleted = db_session.get(Film, film.id)
    assert deleted is None


def test_delete_film_unauthorized(unauth_client, film):
    response = unauth_client.delete(f"/films/{film.id}")
    assert response.status_code == 401


def test_delete_film_not_found(client):
    response = client.delete("/films/999")
    assert response.status_code == 404


def test_delete_film_with_inventory(client, film, inventory, db_session):
    response = client.delete(f"/films/{film.id}")
    assert response.status_code == 409
    assert db_session.get(Film, film.id) is not None


def test_delete_film_with_actors(client, film, film_actor, db_session):
    response = client.delete(f"/films/{film.id}")
    assert response.status_code == 409
    assert db_session.get(Film, film.id) is not None


def test_delete_film_with_categories(client, film, film_category, db_session):
    response = client.delete(f"/films/{film.id}")
    assert response.status_code == 409
    assert db_session.get(Film, film.id) is not None


def test_get_film_inventories(client, film, inventory):
    response = client.get(f"/films/{film.id}/inventories")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["id"] == inventory.id


def test_get_film_inventories_unauthorized(unauth_client, film):
    response = unauth_client.get(f"/films/{film.id}/inventories")
    assert response.status_code == 401


def test_get_film_inventories_empty(client, film):
    response = client.get(f"/films/{film.id}/inventories")
    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_get_film_inventories_not_found(client):
    response = client.get("/films/999/inventories")
    assert response.status_code == 404
