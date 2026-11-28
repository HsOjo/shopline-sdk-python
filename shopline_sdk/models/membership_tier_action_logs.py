"""Shopline API 数据模型 - MembershipTierActionLogs"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .membership_tier import MembershipTier
    from .membership_tier_action_log import MembershipTierActionLog
    from .paginatable import Paginatable


class MembershipTierActionLogs(BaseModel):
    items: "Optional[List[MembershipTierActionLog]]" = None
    pagination: "Optional[Paginatable]" = None