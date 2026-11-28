"""Shopline API 数据模型 - ReturnOrderPromotionItem"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .money import Money
    from .order import Order
    from .order_promotion_item import OrderPromotionItem
    from .promotion import Promotion
    from .return_order import ReturnOrder


class ReturnOrderPromotionItem(BaseModel):
    id: Optional[str] = None
    """Return Order Promotion Item ID"""
    order_promotion_item_id: Optional[str] = None
    """Order Promotion Item ID"""
    return_order_id: Optional[str] = None
    """Return Order ID"""
    discounted_amount: "Optional[Money]" = None
    updated_at: Optional[str] = None
    """Updated Time 更新時間"""
    created_at: Optional[str] = None
    """Created Time 創造時間"""