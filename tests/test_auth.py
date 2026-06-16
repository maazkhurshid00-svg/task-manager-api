def test_signup(client):
    response = client.post("/auth/signup", json={"email": "test@example.com", "password": "secret123"})
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "id" in data


def test_signup_duplicate_email(client):
    client.post("/auth/signup", json={"email": "dup@example.com", "password": "secret123"})
    response = client.post("/auth/signup", json={"email": "dup@example.com", "password": "secret123"})
    assert response.status_code == 400


def test_login_success(client):
    client.post("/auth/signup", json={"email": "login@example.com", "password": "secret123"})
    response = client.post(
        "/auth/login", data={"username": "login@example.com", "password": "secret123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password(client):
    client.post("/auth/signup", json={"email": "wrong@example.com", "password": "secret123"})
    response = client.post(
        "/auth/login", data={"username": "wrong@example.com", "password": "badpassword"}
    )
    assert response.status_code == 401