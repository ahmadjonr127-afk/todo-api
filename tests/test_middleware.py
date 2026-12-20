from fastapi.testclient import TestClient


def test_middleware_adds_timing_and_generated_request_id(client: TestClient) -> None:
    response = client.get("/info")
    assert response.status_code == 200
    assert "X-Process-Time" in response.headers
    assert response.headers["X-Process-Time"].endswith("ms")
    assert "X-Request-ID" in response.headers
    assert len(response.headers["X-Request-ID"]) > 0


def test_middleware_preserves_incoming_request_id(client: TestClient) -> None:
    custom_id = "req-test-12345"
    response = client.get("/info", headers={"X-Request-ID": custom_id})
    assert response.status_code == 200
    assert response.headers["X-Request-ID"] == custom_id


def test_middleware_headers_present_on_domain_error(client: TestClient) -> None:
    custom_id = "req-not-found-99"
    response = client.get("/todos/999", headers={"X-Request-ID": custom_id})
    assert response.status_code == 404
    assert response.headers["X-Request-ID"] == custom_id
    assert "X-Process-Time" in response.headers
    assert response.json()["request_id"] == custom_id


def test_cors_headers_enabled_in_debug(client: TestClient) -> None:
    response = client.get("/info", headers={"Origin": "http://localhost:3000"})
    assert response.status_code == 200
    assert response.headers.get("access-control-allow-origin") == "*"
