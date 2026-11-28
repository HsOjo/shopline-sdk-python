"""Shopline API 数据模型 - ProductSubscriptionUpdateErrorResponse"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .product import Product
    from .product_subscription import ProductSubscription
    from .product_subscription_update import ProductSubscriptionUpdate



class ErrorConfig(BaseModel):
    """Configuration model for error"""
    code: str
    message: str

class ProductSubscriptionUpdateErrorResponse(BaseModel):
    data: Dict[str, Any]
    error: ErrorConfig
    trace_id: str