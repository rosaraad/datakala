
import pytest
from pydantic import ValidationError

from app.product import ProductInfo, ProductRequest


# ProductInfo Tests

def test_product_info_with_valid_data():
    product = ProductInfo(
        product_name="Samsung Galaxy A55",
        category="Mobile",
        specifications=["256GB storage", "8GB RAM"],
        price=25000000
    )

    assert product.product_name == "Samsung Galaxy A55"
    assert product.category == "Mobile"
    assert product.specifications == ["256GB storage", "8GB RAM"]
    assert product.price == 25000000


def test_product_info_with_price_range():
    product = ProductInfo(
        product_name="Samsung Galaxy A55",
        price=[23000000, 25000000]
    )

    assert product.price == [23000000, 25000000]


def test_product_info_with_missing_optional_fields():
    product = ProductInfo()

    assert product.product_name is None
    assert product.category is None
    assert product.specifications == []
    assert product.price is None


def test_product_info_with_empty_specifications():
    product = ProductInfo(specifications=[])

    assert product.specifications == []


def test_product_info_specifications_default_is_independent():
    product1 = ProductInfo()
    product2 = ProductInfo()

    product1.specifications.append("8GB RAM")

    assert product2.specifications == []


def test_product_info_with_invalid_specifications():
    with pytest.raises(ValidationError):
        ProductInfo(specifications="8GB RAM")


# ProductRequest Tests

def test_product_request_with_valid_data():
    request = ProductRequest(
        comment="این گوشی کیفیت خوبی دارد.",
        api_key="test-api-key"
    )

    assert request.comment == "این گوشی کیفیت خوبی دارد."
    assert request.api_key == "test-api-key"


def test_product_request_with_empty_strings():
    request = ProductRequest(
        comment="",
        api_key=""
    )

    assert request.comment == ""
    assert request.api_key == ""


def test_product_request_with_missing_fields():
    with pytest.raises(ValidationError):
        ProductRequest(comment="این گوشی خوب است.")
