
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app
from app.product import ProductInfo


client = TestClient(app)


def test_home_page():
    """Test that the home page loads successfully."""

    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


@patch("app.main.generate_product_info")
def test_extract_product_success(mock_generate):
    """Test successful product extraction."""

    mock_generate.return_value = ProductInfo(
        product_name="Samsung Galaxy A50",
        category="گوشی موبایل",
        specifications=["رم 6 گیگابایت"],
        price=12000000
    )

    response = client.post(
        "/api/extract",
        json={
            "comment": "گوشی سامسونگ Galaxy A50 با رم 6 گیگابایت خریدم.",
            "api_key": "test-api-key"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["input_text"] == "گوشی سامسونگ Galaxy A50 با رم 6 گیگابایت خریدم."
    assert data["extracted_info"]["product_name"] == "Samsung Galaxy A50"
    assert data["extracted_info"]["category"] == "گوشی موبایل"
    assert data["extracted_info"]["specifications"] == ["رم 6 گیگابایت"]
    assert data["extracted_info"]["price"] == 12000000

    mock_generate.assert_called_once()


def test_extract_product_empty_comment():
    """Test API response when the comment is empty."""

    response = client.post(
        "/api/extract",
        json={
            "comment": "   ",
            "api_key": "test-api-key"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Product description cannot be empty."


def test_extract_product_empty_api_key():
    """Test API response when the API key is empty."""

    response = client.post(
        "/api/extract",
        json={
            "comment": "یک گوشی خریدم.",
            "api_key": "   "
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "API Key is required."


@patch("app.main.generate_product_info")
def test_extract_product_api_error(mock_generate):
    """Test API response when product extraction fails."""

    mock_generate.side_effect = Exception("API request failed")

    response = client.post(
        "/api/extract",
        json={
            "comment": "یک گوشی خریدم.",
            "api_key": "test-api-key"
        }
    )

    assert response.status_code == 500
    assert response.json()["detail"] == (
        "Product extraction failed. Please check your API Key, quota, and try again."
    )


def test_extract_product_missing_fields():
    """Test API validation when required fields are missing."""

    response = client.post(
        "/api/extract",
        json={
            "comment": "یک گوشی خریدم."
        }
    )

    assert response.status_code == 422
