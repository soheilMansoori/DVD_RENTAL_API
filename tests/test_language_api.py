from app.language.model import Language


def test_get_all_languages(unauth_client, language):
    response = unauth_client.get("/languages")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1
    assert data["items"][0]["id"] == language.id
    assert "name" in data["items"][0]


def test_get_language_by_id(unauth_client, language):
    response = unauth_client.get(f"/languages/{language.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == language.id
    assert data["name"] == language.name
    assert "created_at" in data
    assert "updated_at" in data


def test_get_language_not_found(unauth_client):
    response = unauth_client.get("/languages/999")
    assert response.status_code == 404


def test_get_language_films(unauth_client, language, film):
    response = unauth_client.get(f"/languages/{language.id}/films")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1

    item = data["items"][0]
    assert item["id"] == film.id
    assert "title" in item
    assert item["language_id"] == language.id


def test_get_language_films_empty(unauth_client, language):
    response = unauth_client.get(f"/languages/{language.id}/films")
    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_get_language_films_not_found(unauth_client):
    response = unauth_client.get("/languages/999/films")
    assert response.status_code == 404


def test_create_language(client):
    response = client.post(
        "/languages",
        json={"name": "French"},
    )
    assert response.status_code == 201

    data = response.json()
    assert data["name"] == "French"
    assert "id" in data


def test_create_language_unauthorized(unauth_client):
    response = unauth_client.post(
        "/languages",
        json={"name": "French"},
    )
    assert response.status_code == 401


def test_create_language_duplicate(client, language):
    response = client.post(
        "/languages",
        json={"name": language.name},
    )
    assert response.status_code == 409


def test_delete_language(client, language, db_session):
    response = client.delete(f"/languages/{language.id}")
    assert response.status_code == 204

    deleted = db_session.get(Language, language.id)
    assert deleted is None


def test_delete_language_unauthorized(unauth_client, language):
    response = unauth_client.delete(f"/languages/{language.id}")
    assert response.status_code == 401


def test_delete_language_not_found(client):
    response = client.delete("/languages/999")
    assert response.status_code == 404


def test_delete_language_with_films(client, language, film, db_session):
    response = client.delete(f"/languages/{language.id}")
    assert response.status_code == 409

    existing = db_session.get(Language, language.id)
    assert existing is not None
