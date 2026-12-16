import json

from app.product import ProductInfo


def create_json_output(
    original_text: str,
    product_info: ProductInfo
) -> dict:

    return {
        "input_text": original_text,
        "extracted_info": product_info.model_dump(mode="json")
    }


def export_json(data: dict) -> str:
    """
    Convert extracted information to JSON string.
    """

    return json.dumps(
        data,
        ensure_ascii=False,
        indent=4
    )