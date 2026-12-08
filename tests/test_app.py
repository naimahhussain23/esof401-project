from app.app import app

def test_health_endpoint():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"

def test_create_and_list_todos():
    client = app.test_client()
    create_res = client.post("/todos", json={"task": "Test item"})
    assert create_res.status_code == 201

    list_res = client.get("/todos")
    assert list_res.status_code == 200
    items = list_res.get_json()
    assert any(item["task"] == "Test item" for item in items)
