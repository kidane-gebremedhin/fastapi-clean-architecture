from fastapi.testclient import TestClient
from uuid import uuid4


def test_todo_crud_operations(client: TestClient, auth_headers):
    response = client.post(
        "/todos",
        headers=auth_headers,
        json={
            "description": "Test todo item"
        }
    )
    assert response.status_code == 201
    todo_data = response.json()
    assert "id" in todo_data
    assert todo_data["description"] == "Test todo item"
    assert not todo_data["is_completed"]
    assert todo_data["completed_at"] is None

    response = client.get("/todos", headers=auth_headers)
    assert response.status_code == 200
    todos = response.json()
    assert len(todos) > 0
    assert any(todo["id"] == todo_data["id"] for todo in todos)

    # Get specific todo
    response = client.get(f"/todos/{todo_data["id"]}", headers=auth_headers)
    assert response.status_code == 200
    todo = response.json()
    assert todo["id"] == todo_data["id"]
    assert todo["description"] == todo_data["description"]
    assert todo["is_completed"] == todo_data["is_completed"]
    assert todo["completed_at"] == todo_data["completed_at"]

    # Get specific todo
    response = client.put(
        f"/todos/{todo_data["id"]}",
        headers=auth_headers,
        json={
            "description": "Updated todo description"
        }
    )
    assert response.status_code == 200
    todo = response.json()
    assert todo["description"] == "Updated todo description"

    # Mark todo as completed
    response = client.put(
        f"/todos/{todo_data["id"]}/complete", headers=auth_headers)
    assert response.status_code == 200
    todo_data = response.json()
    assert todo_data["is_completed"]
    assert todo_data["completed_at"] is not None

    # Delete todo
    response = client.delete(f"/todos/{todo_data["id"]}", headers=auth_headers)
    assert response.status_code == 204

    # Verify deletion
    response = client.get(f"/todos/{todo_data["id"]}", headers=auth_headers)
    assert response.status_code == 404


def test_todos_endpoint_authorization(client: TestClient, auth_headers):
    response = client.post(
        "/todos/",
        headers=auth_headers,
        json={
            "description": "Test todo item"
        }
    )

    todo_id = response.json()["id"]

    # Now do not pass auth_headers
    endpoints = [
        ("GET", "/todos"),
        ("GET", f"/todos/{todo_id}"),
        ("POST", "/todos"),
        ("PUT", f"/todos/{todo_id}"),
        ("PUT", f"/todos/{todo_id}/complete"),
        ("DELETE", f"/todos/{todo_id}")
    ]

    for method, endpoint in endpoints:
        response = client.request(method, endpoint)
        assert response.status_code == 401


def test_todo_not_found(client: TestClient, auth_headers):
    non_existent_id = str(uuid4())

    response = client.get(f"/todos/{non_existent_id}", headers=auth_headers)
    assert response.status_code == 404

    response = client.put(
        f"/todos/{non_existent_id}",
        headers=auth_headers,
        json={
            "description": "Updated Todo description"
        }
    )
    assert response.status_code == 404

    response = client.put(
        f"/todos/{non_existent_id}/complete", headers=auth_headers)
    assert response.status_code == 404

    response = client.delete(f"/todos/{non_existent_id}", headers=auth_headers)
    assert response.status_code == 404
