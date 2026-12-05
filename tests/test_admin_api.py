from app.admin.model import Admin


def test_admin_login_success(unauth_client, super_admin):
    response = unauth_client.post(
        "/admins/login",
        json={"username": "superadmin", "password": "superpass123"},
    )
    assert response.status_code == 200

    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"


def test_admin_login_wrong_password(unauth_client, super_admin):
    response = unauth_client.post(
        "/admins/login",
        json={"username": "superadmin", "password": "wrongpassword"},
    )
    assert response.status_code == 401


def test_admin_login_user_not_found(unauth_client):
    response = unauth_client.post(
        "/admins/login",
        json={"username": "unknown", "password": "whatever"},
    )
    assert response.status_code == 401


def test_get_admin_me(client, normal_admin):
    response = client.get("/admins/me")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == normal_admin.id
    assert data["username"] == "normaladmin"
    assert "password" not in data


def test_get_admin_me_without_token(unauth_client):
    response = unauth_client.get("/admins/me")
    assert response.status_code == 401


def test_get_admin_me_invalid_token(unauth_client):
    response = unauth_client.get(
        "/admins/me",
        headers={"Authorization": "Bearer invalid.token.here"},
    )
    assert response.status_code == 401


def test_change_password_success(client, normal_admin, unauth_client):
    response = client.post(
        "/admins/change-password",
        json={
            "current_password": "adminpass123",
            "new_password": "newpass456",
        },
    )
    assert response.status_code == 204

    login_res = unauth_client.post(
        "/admins/login",
        json={"username": "normaladmin", "password": "newpass456"},
    )
    assert login_res.status_code == 200


def test_change_password_wrong_current(client):
    response = client.post(
        "/admins/change-password",
        json={
            "current_password": "wrongpass",
            "new_password": "newpass456",
        },
    )
    assert response.status_code == 400


def test_refresh_token_success(unauth_client, super_admin):
    login_res = unauth_client.post(
        "/admins/login",
        json={"username": "superadmin", "password": "superpass123"},
    )
    refresh_token = login_res.json()["refresh_token"]

    response = unauth_client.post(
        "/admins/refresh",
        json={"refresh_token": refresh_token},
    )
    assert response.status_code == 200

    data = response.json()
    assert "access_token" in data
    assert "refresh_token" in data


def test_refresh_token_invalid(unauth_client):
    response = unauth_client.post(
        "/admins/refresh",
        json={"refresh_token": "invalid.token"},
    )
    assert response.status_code == 401


def test_get_all_admins(super_client, super_admin, normal_admin):
    response = super_client.get("/admins")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] >= 2
    assert "items" in data


def test_get_all_admins_forbidden_for_normal_admin(client):
    response = client.get("/admins")
    assert response.status_code == 403


def test_create_admin(super_client):
    response = super_client.post(
        "/admins",
        json={
            "email": "newadmin@example.com",
            "username": "newadmin",
            "password": "password123",
            "is_super_admin": False,
        },
    )
    assert response.status_code == 201

    data = response.json()
    assert data["username"] == "newadmin"
    assert data["email"] == "newadmin@example.com"
    assert "password" not in data


def test_create_admin_duplicate_username(super_client, normal_admin):
    response = super_client.post(
        "/admins",
        json={
            "email": "unique@example.com",
            "username": normal_admin.username,
            "password": "password123",
            "is_super_admin": False,
        },
    )
    assert response.status_code == 409


def test_create_admin_forbidden_for_normal_admin(client):
    response = client.post(
        "/admins",
        json={
            "email": "x@example.com",
            "username": "someone",
            "password": "password123",
            "is_super_admin": False,
        },
    )
    assert response.status_code == 403


def test_get_admin_by_id(super_client, normal_admin):
    response = super_client.get(f"/admins/{normal_admin.id}")
    assert response.status_code == 200
    assert response.json()["id"] == normal_admin.id


def test_get_admin_not_found(super_client):
    response = super_client.get("/admins/99999")
    assert response.status_code == 404


def test_patch_admin(super_client, normal_admin):
    response = super_client.patch(
        f"/admins/{normal_admin.id}",
        json={"username": "patched_admin"},
    )
    assert response.status_code == 200
    assert response.json()["username"] == "patched_admin"


def test_delete_admin(super_client, normal_admin, db_session):
    response = super_client.delete(f"/admins/{normal_admin.id}")
    assert response.status_code == 204

    deleted = db_session.get(Admin, normal_admin.id)
    assert deleted is None


def test_delete_admin_self_not_allowed(super_client, super_admin):
    response = super_client.delete(f"/admins/{super_admin.id}")
    assert response.status_code == 400
