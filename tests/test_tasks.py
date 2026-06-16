def _get_token(client, email="taskuser@example.com", password="secret123"):
    client.post("/auth/signup", json={"email": email, "password": password})
    response = client.post("/auth/login", data={"username": email, "password": password})
    return response.json()["access_token"]


def _auth_headers(client):
    token = _get_token(client)
    return {"Authorization": f"Bearer {token}"}


def test_create_task(client):
    headers = _auth_headers(client)
    response = client.post("/tasks/", json={"title": "Write tests"}, headers=headers)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Write tests"
    assert data["status"] == "pending"


def test_create_task_requires_auth(client):
    response = client.post("/tasks/", json={"title": "No auth"})
    assert response.status_code == 401


def test_list_tasks_only_returns_own_tasks(client):
    headers_a = _auth_headers(client)
    client.post("/tasks/", json={"title": "User A task"}, headers=headers_a)

    headers_b = _auth_headers_for(client, "other@example.com")
    client.post("/tasks/", json={"title": "User B task"}, headers=headers_b)

    response = client.get("/tasks/", headers=headers_a)
    titles = [t["title"] for t in response.json()]
    assert titles == ["User A task"]


def _auth_headers_for(client, email):
    token = _get_token(client, email=email)
    return {"Authorization": f"Bearer {token}"}


def test_update_task(client):
    headers = _auth_headers(client)
    create_resp = client.post("/tasks/", json={"title": "Original"}, headers=headers)
    task_id = create_resp.json()["id"]

    update_resp = client.put(
        f"/tasks/{task_id}", json={"status": "done"}, headers=headers
    )
    assert update_resp.status_code == 200
    assert update_resp.json()["status"] == "done"
    assert update_resp.json()["title"] == "Original"


def test_delete_task(client):
    headers = _auth_headers(client)
    create_resp = client.post("/tasks/", json={"title": "To delete"}, headers=headers)
    task_id = create_resp.json()["id"]

    delete_resp = client.delete(f"/tasks/{task_id}", headers=headers)
    assert delete_resp.status_code == 204

    get_resp = client.get(f"/tasks/{task_id}", headers=headers)
    assert get_resp.status_code == 404


def test_get_nonexistent_task(client):
    headers = _auth_headers(client)
    response = client.get("/tasks/9999", headers=headers)
    assert response.status_code == 404