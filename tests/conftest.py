import pytest
from fastapi.testclient import TestClient

from main import create_app


@pytest.fixture
def client() -> TestClient:
    """Provide an isolated TestClient with a fresh TodoStore per test."""
    application = create_app()
    with TestClient(application) as test_client:
        yield test_client
