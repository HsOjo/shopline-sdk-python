"""Shopline API 数据模型 - SellingPlan"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .selling_plan_delivery_policy import SellingPlanDeliveryPolicy


class SellingPlan(BaseModel):
    selling_plan_id: Optional[str] = None
    """The ID of the selling plan."""
    name: Optional[str] = None
    """The name describes the selling plan content. Max 100 characters."""
    description: Optional[str] = None
    """Buyer facing string which describes the selling plan commitment. Max 500 characters."""
    category: Optional[Union[Literal['preorder', 'crowdfunding', 'other'], str]] = None
    """The category used to classify this selling plan for reporting purposes."""
    delivery_policy: "Optional[SellingPlanDeliveryPolicy]" = None