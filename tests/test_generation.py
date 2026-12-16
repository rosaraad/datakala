
import json
from unittest.mock import patch, MagicMock

import pytest
from pydantic import ValidationError

from app.services.generation import generate_product_info, MODEL_NAME
from app.product import ProductInfo


@patch("app.services.generation.genai.Client")
def test_generate_product_info_success(mock_client):
    """Test successful product information extraction."""

    expected_data = {
        "product_name": "Samsung Galaxy A50",
        "category": "گوشی موبایل",
        "specifications": [
            "حافظه داخلی 128 گیگابایت",
            "رم 6 گیگابایت"
        ],
        "price": 12000000
    }

    mock_response = MagicMock()
    mock_response.text = json.dumps(expected_data, ensure_ascii=False)

    mock_client.return_value.models.generate_content.return_value = mock_response

    result = generate_product_info(
        comment="گوشی سامسونگ گلکسی A50 با حافظه 128 گیگابایت خریدم.",
        api_key="test-api-key"
    )

    assert isinstance(result, ProductInfo)
    assert result.product_name == expected_data["product_name"]
    assert result.category == expected_data["category"]
    assert result.specifications == expected_data["specifications"]
    assert result.price == expected_data["price"]


@patch("app.services.generation.genai.Client")
def test_generate_product_info_with_missing_fields(mock_client):
    """Test extraction when some fields are missing."""

    expected_data = {
        "product_name": None,
        "category": "لوازم خانگی",
        "specifications": [],
        "price": None
    }

    mock_response = MagicMock()
    mock_response.text = json.dumps(expected_data, ensure_ascii=False)

    mock_client.return_value.models.generate_content.return_value = mock_response

    result = generate_product_info(
        comment="یک وسیله برای خانه خریدم.",
        api_key="test-api-key"
    )

    assert result.product_name is None
    assert result.category == "لوازم خانگی"
    assert result.specifications == []
    assert result.price is None


@patch("app.services.generation.genai.Client")
def test_generate_product_info_with_price_range(mock_client):
    """Test extraction of a price range."""

    expected_data = {
        "product_name": "Samsung Galaxy A50",
        "category": "گوشی موبایل",
        "specifications": [],
        "price": [10000000, 12000000]
    }

    mock_response = MagicMock()
    mock_response.text = json.dumps(expected_data, ensure_ascii=False)

    mock_client.return_value.models.generate_content.return_value = mock_response

    result = generate_product_info(
        comment="قیمت گوشی بین ده تا دوازده میلیون تومان بود.",
        api_key="test-api-key"
    )

    assert result.price == [10000000, 12000000]


@patch("app.services.generation.genai.Client")
def test_generate_product_info_api_error(mock_client):
    """Test handling of Gemini API errors."""

    mock_client.return_value.models.generate_content.side_effect = Exception(
        "API request failed"
    )

    with pytest.raises(Exception, match="API request failed"):
        generate_product_info(
            comment="یک گوشی خریدم.",
            api_key="test-api-key"
        )


@patch("app.services.generation.genai.Client")
def test_generate_product_info_invalid_json(mock_client):
    """Test handling of invalid JSON responses."""

    mock_response = MagicMock()
    mock_response.text = "Invalid JSON response"

    mock_client.return_value.models.generate_content.return_value = mock_response

    with pytest.raises(ValidationError):
        generate_product_info(
            comment="یک گوشی خریدم.",
            api_key="test-api-key"
        )


@patch("app.services.generation.genai.Client")
def test_generate_product_info_client_configuration(mock_client):
    """Test Gemini client and generation configuration."""

    mock_response = MagicMock()
    mock_response.text = json.dumps({
        "product_name": None,
        "category": None,
        "specifications": [],
        "price": None
    })

    mock_client.return_value.models.generate_content.return_value = mock_response

    generate_product_info(
        comment="یک محصول خریدم.",
        api_key="test-api-key"
    )

    mock_client.assert_called_once_with(api_key="test-api-key")

    mock_client.return_value.models.generate_content.assert_called_once()

    call_kwargs = (
        mock_client.return_value.models.generate_content.call_args.kwargs
    )

    assert call_kwargs["model"] == MODEL_NAME
    assert "یک محصول خریدم." in call_kwargs["contents"]
    assert call_kwargs["config"].temperature == 0
    assert call_kwargs["config"].response_mime_type == "application/json"
