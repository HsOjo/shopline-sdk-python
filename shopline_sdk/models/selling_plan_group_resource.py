"""Shopline API 数据模型 - SellingPlanGroupResource"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .selling_plan import SellingPlan
    from .selling_plan_group import SellingPlanGroup


class SellingPlanGroupResource(BaseModel):
    product_id: Optional[str] = None
    """The ID of the product to associate with the selling plan group."""
    sku_ids: Optional[List[str]] = None
    """The IDs of the variants to associate with the selling plan group."""