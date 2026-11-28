"""Shopline API 数据模型 - ProductSubscriptionUpdateResponse"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .product import Product
    from .product_subscription import ProductSubscription
    from .product_subscription_update import ProductSubscriptionUpdate


class ProductSubscriptionUpdateResponse(BaseModel):
    data: "ProductSubscriptionUpdate"
    error: Dict[str, Any]
    trace_id: str