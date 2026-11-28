"""Shopline API 数据模型 - OrderActionLogs"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .order import Order
    from .order_action_log import OrderActionLog


class OrderActionLogs(BaseModel):
    items: "Optional[List[OrderActionLog]]" = None