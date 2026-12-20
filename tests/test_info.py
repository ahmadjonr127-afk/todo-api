from fastapi.testclient import TestClient

from app.core.config import Settings, get_settings
from main import create_app


def test_health_check(client: TestClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "Todo API" in body["message"]


def test_get_info_reads_env_settings(client: TestClient) -> None:
    get_settings.cache_clear()
    settings = get_settings()
    assert settings.app_version == "1.0.0"

    response = client.get("/info")
    assert response.status_code == 200
    assert response.json() == {
        "app_name": settings.app_name,
        "app_version": "1.0.0",
        "debug": settings.debug,
    }


def test_get_info_reflects_custom_settings() -> None:
    custom = Settings(app_name="Custom Todo", app_version="2.3.4", debug=False)
    app = create_app(custom_settings=custom)
    with TestClient(app) as custom_client:
        response = custom_client.get("/info")
        assert response.status_code == 200
        assert response.json() == {
            "app_name": "Custom Todo",
            "app_version": "2.3.4",
            "debug": False,
        }


def test_docs_and_openapi_schema(client: TestClient) -> None:
    docs_response = client.get("/docs")
    assert docs_response.status_code == 200
    assert "SwaggerUIBundle" in docs_response.text

    schema_response = client.get("/openapi.json")
    assert schema_response.status_code == 200
    schema = schema_response.json()

    assert schema["info"]["version"] == "1.0.0"
    assert "/info" in schema["paths"]
    assert "/todos" in schema["paths"]

    list_todos_op = schema["paths"]["/todos"]["get"]
    assert list_todos_op["tags"] == ["Vazifalar"]
    param_names = {p["name"] for p in list_todos_op["parameters"]}
    assert {"page", "limit", "completed", "priority", "search"}.issubset(param_names)
