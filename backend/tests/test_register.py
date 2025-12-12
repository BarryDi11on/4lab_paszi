def test_successful_registration(client):
    response = client.post(
        "/api/register",
        json={"login": "testuser", "password": "TestPass123!"}
    )
    assert response.status_code == 201
    assert response.json()["message"] == "user создан"


def test_duplicate_login(client):
    client.post(
        "/api/register",
        json={"login": "duplicate_user", "password": "TestPass123!"}
    )

    response = client.post(
        "/api/register",
        json={"login": "duplicate_user", "password": "AnotherPass456@"}
    )
    assert response.status_code == 409
    assert "уже существует" in response.json()["detail"]


def test_weak_password(client):
    response = client.post(
        "/api/register",
        json={"login": "testuser2", "password": "weak"}
    )
    assert response.status_code == 422


def test_invalid_login_format(client):
    response = client.post(
        "/api/register",
        json={"login": "ab", "password": "TestPass123!"}
    )
    assert response.status_code == 422


def test_password_without_uppercase(client):
    response = client.post(
        "/api/register",
        json={"login": "testuser3", "password": "testpass123!"}
    )
    assert response.status_code == 422


def test_password_without_special_char(client):
    response = client.post(
        "/api/register",
        json={"login": "testuser4", "password": "TestPass123"}
    )
    assert response.status_code == 422

