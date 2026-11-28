"""Shopline API 数据模型 - ReturnOrderRefData"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .order import Order
    from .return_order import ReturnOrder


class ReturnOrderRefData(BaseModel):
    return_order_revamp: Optional[str] = None
    """Return order revamp feature flag"""