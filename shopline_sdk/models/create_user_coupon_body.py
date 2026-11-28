"""Shopline API 数据模型 - CreateUserCouponBody"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .user_coupon import UserCoupon



class User_CouponConfig(BaseModel):
    """Configuration model for user_coupon"""
    customer_id: Optional[str] = None
    promotion_id: Optional[str] = None

class CreateUserCouponBody(BaseModel):
    """Payload for creating user coupon"""
    user_coupon: User_CouponConfig
    mail_notify: Optional[bool] = None
    sms_notify: Optional[bool] = None