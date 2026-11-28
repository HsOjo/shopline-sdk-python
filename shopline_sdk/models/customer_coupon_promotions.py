"""Shopline API 数据模型 - CustomerCouponPromotions"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .customer import Customer
    from .customer_promotion import CustomerPromotion
    from .promotion import Promotion


class CustomerCouponPromotions(BaseModel):
    promotion_id: "Optional[CustomerPromotion]" = Field(default=None, alias="{promotion_id}")