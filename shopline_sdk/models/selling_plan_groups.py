"""Shopline API 数据模型 - SellingPlanGroups"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .paginatable import Paginatable
    from .selling_plan import SellingPlan
    from .selling_plan_group import SellingPlanGroup


class SellingPlanGroups(BaseModel):
    items: "Optional[List[SellingPlanGroup]]" = None
    pagination: "Optional[Paginatable]" = None
    last_id: Optional[str] = None