"""
API Endpoint Tests
"""

import pytest
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "NeuroVet AI" in response.json()["message"]


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_classes():
    """Test get classes endpoint"""
    response = client.get("/api/v1/classes")
    assert response.status_code == 200
    assert "classes" in response.json()
    assert len(response.json()["classes"]) > 0


def test_analyze_xray_no_file():
    """Test analyze xray without file"""
    response = client.post("/api/v1/analyze/xray")
    assert response.status_code == 422  # Validation error


def test_analyze_xray_with_file():
    """Test analyze xray with file"""
    # Create dummy image
    from PIL import Image
    import io

    img = Image.new('RGB', (224, 224), color='white')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)

    response = client.post(
        "/api/v1/analyze/xray",
        files={"file": ("test.jpg", img_bytes, "image/jpeg")}
    )

    assert response.status_code == 200
    assert "diagnosis" in response.json()
    assert "confidence" in response.json()
