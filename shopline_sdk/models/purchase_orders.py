"""Shopline API 数据模型 - PurchaseOrders"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .order import Order
    from .paginatable import Paginatable
    from .purchase_order import PurchaseOrder


class PurchaseOrders(BaseModel):
    pagination: "Optional[Paginatable]" = None
    items: "Optional[List[PurchaseOrder]]" = None