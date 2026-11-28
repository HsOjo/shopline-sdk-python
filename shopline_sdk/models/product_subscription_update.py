"""Shopline API 数据模型 - ProductSubscriptionUpdate"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .product import Product
    from .product_subscription import ProductSubscription
    from .status import status


class ProductSubscriptionUpdate(BaseModel):
    status: Optional[Union[Literal['active', 'inactive'], str]] = None
    """Status 狀態"""
    next_billing_at: Optional[str] = None
    """Next billing date 下次產單日期"""
    enable_apply_user_credits: Optional[bool] = None
    """Enable apply user credits 是否開啟子單自動折抵購物金"""