"""Shopline API 数据模型 - CheckoutSetting"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .category import Category
    from .translatable import Translatable



class Rounding_SettingConfig(BaseModel):
    """Configuration model for rounding_setting"""
    enabled: Optional[bool] = None
    smallest_denomination: Optional[int] = None
    rounding_mode: Optional[str] = None


class Multi_CheckoutConfig(BaseModel):
    """Configuration model for multi_checkout"""
    enabled: Optional[bool] = None
    cart_tags: Optional[List[Dict[str, Any]]] = None

class CheckoutSetting(BaseModel):
    enable_fast_checkout_qty: Optional[bool] = None
    enable_tc_location_redesign: Optional[bool] = None
    enable_ec_fast_checkout: Optional[bool] = None
    enable_sc_fast_checkout: Optional[bool] = None
    checkout_without_customer_name: Optional[bool] = None
    enforce_user_login_on_checkout: Optional[bool] = None
    checkout_without_email: Optional[bool] = None
    enabled_abandoned_cart_notification: Optional[bool] = None
    enable_membership_autocheck: Optional[bool] = None
    enable_subscription_autocheck: Optional[bool] = None
    rounding_setting: Optional[Rounding_SettingConfig] = None
    multi_checkout: Optional[Multi_CheckoutConfig] = None
    enable_lock_cart_sc_product: Optional[bool] = None
    """Whether products added to the cart from social commerce channels (live/post) are locked, so buyers cannot remove them from the cart.  是否鎖定透過社群電商（直播／貼文）加入購物車的商品，使買家無法自行從購物車移除'"""