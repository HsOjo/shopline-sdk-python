"""Shopline API 数据模型 - PriceDetail"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .money import Money
    from .product import Product
    from .product_variation import ProductVariation


class PriceDetail(BaseModel):
    variation_key: Optional[str] = None
    """ProductVariation's ID 商品規格ID"""
    price: "Optional[Money]" = None
    price_sale: "Optional[Money]" = None