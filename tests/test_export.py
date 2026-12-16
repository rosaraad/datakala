import json

from app.product import ProductInfo
from app.services.export import create_json_output, export_json


def test_create_json_output():
    product = ProductInfo(
        product_name="Samsung Galaxy A55",
        category="Mobile",
        specifications=["8GB RAM", "256GB Storage"],
        price=25000000
    )

    result = create_json_output(
        original_text="گوشی سامسونگ گلکسی A55",
        product_info=product
    )

    assert result["input_text"] == "گوشی سامسونگ گلکسی A55"

    assert result["extracted_info"] == {
        "product_name": "Samsung Galaxy A55",
        "category": "Mobile",
        "specifications": ["8GB RAM", "256GB Storage"],
        "price": 25000000
    }


def test_create_json_output_with_empty_product():
    product = ProductInfo()

    result = create_json_output(
        original_text="یک محصول نامشخص",
        product_info=product
    )

    assert result["input_text"] == "یک محصول نامشخص"
    assert result["extracted_info"]["product_name"] is None
    assert result["extracted_info"]["category"] is None
    assert result["extracted_info"]["specifications"] == []
    assert result["extracted_info"]["price"] is None


def test_export_json():
    data = {
        "input_text": "گوشی سامسونگ",
        "extracted_info": {
            "product_name": "Samsung Galaxy A55",
            "category": "موبایل",
            "specifications": ["حافظه 256 گیگابایت"],
            "price": 25000000
        }
    }

    result = export_json(data)

    assert json.loads(result) == data


def test_export_json_preserves_persian_characters():
    data = {
        "input_text": "کیفیت این گوشی عالی است"
    }

    result = export_json(data)

    assert "کیفیت" in result
    assert "\\u" not in result


def test_export_json_indentation():
    data = {"name": "Samsung"}

    result = export_json(data)

    assert result == json.dumps(
        data,
        ensure_ascii=False,
        indent=4
    )


def test_export_json_with_empty_data():
    result = export_json({})

    assert json.loads(result) == {}