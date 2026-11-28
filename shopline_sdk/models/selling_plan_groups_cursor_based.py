"""Shopline API 数据模型 - SellingPlanGroupsCursorBased"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .cursor_based_paginatable import CursorBasedPaginatable
    from .selling_plan import SellingPlan
    from .selling_plan_group import SellingPlanGroup
    from .selling_plan_groups import SellingPlanGroups


class SellingPlanGroupsCursorBased(BaseModel):
    items: "Optional[List[SellingPlanGroup]]" = None
    last_id: Optional[str] = None
    limit: Optional[int] = None