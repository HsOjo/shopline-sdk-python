"""Shopline API 数据模型 - SellingPlanGroup"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .selling_plan import SellingPlan
    from .selling_plan_group_resource import SellingPlanGroupResource


class SellingPlanGroup(BaseModel):
    group_id: Optional[str] = None
    """The ID of the selling plan group."""
    name: Optional[str] = None
    """Name of the selling plan group. Max 100 characters."""
    description: Optional[str] = None
    """Description of the selling plan group."""
    selling_plans: "Optional[List[SellingPlan]]" = None
    resources: "Optional[List[SellingPlanGroupResource]]" = None