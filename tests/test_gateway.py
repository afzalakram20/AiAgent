from fastapi.testclient import TestClient

from ai_gateway.app import app


def cleanup_records(client: TestClient) -> None:
    """Remove all existing records to ensure test isolation."""

    response = client.get("/api/gateway/records")
    for record in response.json():
        client.delete(f"/api/gateway/records/{record['id']}")


def test_gateway_echo_response():
    client = TestClient(app)
    response = client.post("/api/gateway", json={"prompt": "hello"})
    assert response.status_code == 200
    assert response.json() == {"result": "Echo: hello"}


def test_create_and_retrieve_gateway_record():
    client = TestClient(app)
    cleanup_records(client)

    create_response = client.post(
        "/api/gateway/records", json={"prompt": "store me", "response": "Echo: store me"}
    )
    assert create_response.status_code == 201
    created_record = create_response.json()
    assert created_record["prompt"] == "store me"
    assert created_record["response"] == "Echo: store me"

    list_response = client.get("/api/gateway/records")
    assert list_response.status_code == 200
    records = list_response.json()
    assert len(records) == 1
    assert records[0]["id"] == created_record["id"]

    get_response = client.get(f"/api/gateway/records/{created_record['id']}")
    assert get_response.status_code == 200
    assert get_response.json() == created_record


def test_update_and_delete_gateway_record():
    client = TestClient(app)
    cleanup_records(client)

    create_response = client.post(
        "/api/gateway/records", json={"prompt": "initial", "response": "Echo: initial"}
    )
    record_id = create_response.json()["id"]

    update_response = client.put(
        f"/api/gateway/records/{record_id}",
        json={"response": "Echo: updated"},
    )
    assert update_response.status_code == 200
    assert update_response.json()["response"] == "Echo: updated"
    assert update_response.json()["prompt"] == "initial"

    delete_response = client.delete(f"/api/gateway/records/{record_id}")
    assert delete_response.status_code == 204

    get_after_delete = client.get(f"/api/gateway/records/{record_id}")
    assert get_after_delete.status_code == 404
