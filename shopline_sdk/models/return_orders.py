"""Shopline API 数据模型 - ReturnOrders"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .order import Order
    from .paginatable import Paginatable
    from .return_order import ReturnOrder


class ReturnOrders(BaseModel):
    items: "Optional[List[ReturnOrder]]" = None
    pagination: "Optional[Paginatable]" = None