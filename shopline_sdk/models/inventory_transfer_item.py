"""Shopline API 数据模型 - InventoryTransferItem"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .inventory_transfer import InventoryTransfer
    from .product import Product


class InventoryTransferItem(BaseModel):
    id: Optional[str] = None
    """Inventory transfer item ID 調撥單品項 ID"""
    product_id: Optional[str] = None
    """Product ID 商品 ID"""
    variation_id: Optional[str] = None
    """Variation ID 款式 ID"""
    product_name: Optional[Dict[str, Any]] = None
    """Product name translations 商品名稱"""
    variation_titles: Optional[List[Dict[str, Any]]] = None
    """Variation field titles 款式欄位名稱"""
    variation_name: Optional[Dict[str, Any]] = None
    """Variation value translations 款式名稱"""
    image_url: Optional[str] = None
    """Product image url 商品圖片連結"""
    sku: Optional[str] = None
    """SKU SKU"""
    gtin: Optional[str] = None
    """GTIN GTIN"""
    quantity: Optional[int] = None
    """Quantity 調撥數量"""
    quantity_received: Optional[int] = None
    """Quantity received 已點收數量"""
    product_removed: Optional[bool] = None
    """Whether product is removed 商品是否被移除"""