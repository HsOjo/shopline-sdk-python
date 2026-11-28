"""Shopline API 数据模型 - SellingPlanDeliveryPolicy"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .selling_plan import SellingPlan


class SellingPlanDeliveryPolicy(BaseModel):
    delivery_policy_id: Optional[str] = None
    """The ID of the delivery policy."""
    delivery_trigger: Optional[Union[Literal['EXACT_TIME'], str]] = None
    """A selling plan policy which describes the delivery details."""
    earliest_delivery_time: Optional[str] = None
    """The earliest delivery time of the selling plan."""
    latest_delivery_time: Optional[str] = None
    """The latest delivery time of the selling plan."""