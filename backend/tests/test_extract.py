import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.services import scraper

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_cache(monkeypatch):
    # Ensure cache is cleared before each test
    from backend.app.services.cache import extract_cache
    extract_cache.store.clear()
    yield

def test_valid_url(monkeypatch):
    # Mock the scraper to return deterministic text
    monkeypatch.setattr(scraper, "fetch_and_extract_text", lambda url: "extracted content")
    response = client.post("/api/extract", json={"url": "https://example.com"})
    assert response.status_code == 200
    assert response.json() == {"content": "extracted content"}
    # Second request should hit cache
    response2 = client.post("/api/extract", json={"url": "https://example.com"})
    assert response2.status_code == 200
    assert response2.json() == {"content": "extracted content"}

def test_invalid_url():
    # URL not matching HttpUrl schema should be rejected by FastAPI validation
    response = client.post("/api/extract", json={"url": "invalid-url"})
    assert response.status_code == 422  # Pydantic validation error

def test_unreachable_url(monkeypatch):
    # Mock scraper to return None to simulate fetch failure
    monkeypatch.setattr(scraper, "fetch_and_extract_text", lambda url: None)
    response = client.post("/api/extract", json={"url": "https://nonexistent.example.com"})
    assert response.status_code == 502
    assert response.json()["detail"] == "Failed to fetch or parse the URL"
