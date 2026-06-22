import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient
from backend.main import app

@pytest.fixture
def client():
    # test client for execution context
    return TestClient(app)

@pytest.fixture
def mock_openai():
    with patch("backend.services.httpx.AsyncClient.post") as mock_post:
        yield mock_post