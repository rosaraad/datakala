from typing import Optional, Union
from pydantic import BaseModel, Field


class ProductInfo(BaseModel):
    product_name: Optional[str] = None
    category: Optional[str] = None
    specifications: list[str] = Field(default_factory=list)
    price: Optional[Union[int, list[int]]] = None


class ProductRequest(BaseModel):
    comment: str
    api_key: str