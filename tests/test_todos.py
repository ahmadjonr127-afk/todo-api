from fastapi.testclient import TestClient


def test_create_and_get_todo(client: TestClient) -> None:
    create_resp = client.post(
        "/todos",
        json={
            "title": "  FastAPI darsini tayyorlash  ",
            "description": "Router va handlerlarni ajratish",
            "priority": "high",
        },
    )
    assert create_resp.status_code == 201
    created = create_resp.json()
    assert created["id"] == 1
    assert created["title"] == "FastAPI darsini tayyorlash"
    assert created["description"] == "Router va handlerlarni ajratish"
    assert created["priority"] == "high"
    assert created["completed"] is False

    get_resp = client.get(f"/todos/{created['id']}")
    assert get_resp.status_code == 200
    assert get_resp.json()["title"] == "FastAPI darsini tayyorlash"


def test_create_todo_rejects_blank_title(client: TestClient) -> None:
    resp = client.post("/todos", json={"title": "    "})
    assert resp.status_code == 422


def test_list_todos_pagination_and_filters(client: TestClient) -> None:
    for idx in range(1, 6):
        client.post(
            "/todos",
            json={
                "title": f"Vazifa {idx}",
                "description": "Backend" if idx % 2 == 0 else "Frontend",
                "priority": "high" if idx <= 2 else "low",
                "completed": idx % 2 == 0,
            },
        )

    page_1 = client.get("/todos", params={"page": 1, "limit": 2})
    assert page_1.status_code == 200
    data_1 = page_1.json()
    assert data_1["total"] == 5
    assert data_1["page"] == 1
    assert data_1["limit"] == 2
    assert data_1["pages"] == 3
    assert [item["title"] for item in data_1["items"]] == ["Vazifa 1", "Vazifa 2"]

    page_3 = client.get("/todos", params={"page": 3, "limit": 2})
    assert page_3.status_code == 200
    assert [item["title"] for item in page_3.json()["items"]] == ["Vazifa 5"]

    filtered_completed = client.get("/todos", params={"completed": True})
    assert filtered_completed.status_code == 200
    assert filtered_completed.json()["total"] == 2

    filtered_priority = client.get("/todos", params={"priority": "high"})
    assert filtered_priority.status_code == 200
    assert filtered_priority.json()["total"] == 2

    filtered_search = client.get("/todos", params={"search": "backend"})
    assert filtered_search.status_code == 200
    assert filtered_search.json()["total"] == 2


def test_pagination_validation_bounds(client: TestClient) -> None:
    assert client.get("/todos", params={"page": 0}).status_code == 422
    assert client.get("/todos", params={"limit": 101}).status_code == 422


def test_update_patch_toggle_and_delete_todo(client: TestClient) -> None:
    created = client.post("/todos", json={"title": "Boshlang'ich"}).json()
    todo_id = created["id"]

    put_resp = client.put(
        f"/todos/{todo_id}",
        json={
            "title": "To'liq yangilangan",
            "description": "Yangi tavsif",
            "priority": "low",
            "completed": True,
        },
    )
    assert put_resp.status_code == 200
    assert put_resp.json()["title"] == "To'liq yangilangan"
    assert put_resp.json()["completed"] is True

    patch_resp = client.patch(
        f"/todos/{todo_id}",
        json={"title": "Qisman yangilangan"},
    )
    assert patch_resp.status_code == 200
    assert patch_resp.json()["title"] == "Qisman yangilangan"
    assert patch_resp.json()["description"] == "Yangi tavsif"
    assert patch_resp.json()["completed"] is True

    invalid_patch = client.patch(f"/todos/{todo_id}", json={"title": None})
    assert invalid_patch.status_code == 422

    toggle_resp = client.patch(f"/todos/{todo_id}/toggle")
    assert toggle_resp.status_code == 200
    assert toggle_resp.json()["completed"] is False

    delete_resp = client.delete(f"/todos/{todo_id}")
    assert delete_resp.status_code == 200
    assert delete_resp.json()["deleted_id"] == todo_id

    missing_resp = client.get(f"/todos/{todo_id}")
    assert missing_resp.status_code == 404
    assert "topilmadi" in missing_resp.json()["detail"]


def test_invalid_todo_id_returns_422(client: TestClient) -> None:
    assert client.get("/todos/0").status_code == 422
    assert client.delete("/todos/-1").status_code == 422
