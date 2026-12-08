def test_server_welcome(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_server_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == True


def test_not_found(client):
    response = client.get("/not_found")
    assert response.status_code == 404
    assert response.json() == {"detail": "Not Found"}
