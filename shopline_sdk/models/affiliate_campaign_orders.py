"""Shopline API 数据模型 - AffiliateCampaignOrders"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .affiliate_campaign import AffiliateCampaign
    from .affiliate_campaign_order import AffiliateCampaignOrder
    from .order import Order


class AffiliateCampaignOrders(BaseModel):
    items: "Optional[List[AffiliateCampaignOrder]]" = None
    limit: Optional[int] = None
    """Numbers of Orders"""
    last_id: Optional[str] = None
    """The last ID of the orders"""