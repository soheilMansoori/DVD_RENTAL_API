from app.actor.model import Actor


def test_get_all_actors(unauth_client, actor):
    response = unauth_client.get("/actors")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1


def test_get_actor_by_id(unauth_client, actor):
    response = unauth_client.get(f"/actors/{actor.id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == actor.id
    assert "first_name" in data
    assert "last_name" in data


def test_get_actor_not_found(unauth_client):
    response = unauth_client.get("/actors/999")
    assert response.status_code == 404


def test_get_actor_films(unauth_client, actor, film, film_actor):
    response = unauth_client.get(f"/actors/{actor.id}/films")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["id"] == film.id


def test_get_actor_films_empty(unauth_client, actor):
    response = unauth_client.get(f"/actors/{actor.id}/films")
    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_get_actor_films_not_found(unauth_client):
    response = unauth_client.get("/actors/999/films")
    assert response.status_code == 404


def test_create_actor(client):
    response = client.post(
        "/actors",
        json={"first_name": "soheil", "last_name": "mansoori"},
    )
    assert response.status_code == 201

    data = response.json()
    assert data["first_name"] == "soheil"
    assert data["last_name"] == "mansoori"


def test_create_actor_unauthorized(unauth_client):
    response = unauth_client.post(
        "/actors",
        json={"first_name": "soheil", "last_name": "mansoori"},
    )
    assert response.status_code == 401


def test_update_actor(client, actor):
    response = client.put(
        f"/actors/{actor.id}",
        json={"first_name": "updated_name", "last_name": "updated_lastname"},
    )
    assert response.status_code == 200
    assert response.json()["first_name"] == "updated_name"


def test_update_actor_unauthorized(unauth_client, actor):
    response = unauth_client.put(
        f"/actors/{actor.id}",
        json={"first_name": "updated_name", "last_name": "updated_lastname"},
    )
    assert response.status_code == 401


def test_update_actor_not_found(client):
    response = client.put(
        "/actors/999",
        json={"first_name": "whatever", "last_name": "whatever"},
    )
    assert response.status_code == 404


def test_patch_actor(client, actor):
    response = client.patch(
        f"/actors/{actor.id}",
        json={"first_name": "patched_name"},
    )
    assert response.status_code == 200
    assert response.json()["first_name"] == "patched_name"


def test_patch_actor_unauthorized(unauth_client, actor):
    response = unauth_client.patch(
        f"/actors/{actor.id}",
        json={"first_name": "patched_name"},
    )
    assert response.status_code == 401


def test_patch_actor_not_found(client):
    response = client.patch(
        "/actors/999",
        json={"first_name": "whatever"},
    )
    assert response.status_code == 404


def test_delete_actor(client, actor, db_session):
    response = client.delete(f"/actors/{actor.id}")
    assert response.status_code == 204

    deleted = db_session.get(Actor, actor.id)
    assert deleted is None


def test_delete_actor_unauthorized(unauth_client, actor):
    response = unauth_client.delete(f"/actors/{actor.id}")
    assert response.status_code == 401


def test_delete_actor_not_found(client):
    response = client.delete("/actors/999")
    assert response.status_code == 404
