"""Shopline API 数据模型 - UserCouponRule"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .user_coupon import UserCoupon
    from .status import status


class UserCouponRule(BaseModel):
    id: Optional[str] = None
    membership_tier_id: Optional[str] = None
    """Membership tier's ID 會員等級ID"""
    merchant_id: Optional[str] = None
    promotion_ids: Optional[List[str]] = None
    rule_type: Optional[Union[Literal['all_members_birthday_coupon', 'specific_tiers_birthday_coupon'], str]] = None
    """all_members_birthday_coupon: 全會員生日優惠券 specific_tiers_birthday_coupon: 指定會員等級生日優惠券"""
    status: Optional[Union[Literal['active', 'inactive'], str]] = None