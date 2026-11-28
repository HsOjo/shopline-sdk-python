"""Shopline API 数据模型 - UpdateReturnOrderBody"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .order import Order
    from .return_order import ReturnOrder
    from .status import status


class UpdateReturnOrderBody(BaseModel):
    """Payload for update return order"""
    status: Optional[Union[Literal['confirmed', 'completed', 'cancelled'], str]] = None
    user_credit_expired_at: Optional[str] = None
    """Credit expiry date, a null value means never expired   (After return_order_revamp feature key on)  購物金到期日期, null 表示不會到期 (啟用「return_order_revamp」功能後)"""
    credit_expiry_strategy: Optional[Union[Literal['fixed_date', 'original'], str]] = None
    """Credit expiry strategy, `fixed_date` uses `user_credit_expired_at`   `original` reverts credits by original expiry date and ignores `user_credit_expired_at`   (After return_order_original_user_credit_expiry feature key on)  購物金到期策略, 傳入 fixed_date 使用 user_credit_expired_at;   傳入 original 按照原有效期退還購物金並忽略 user_credit_expired_at   (啟用「return_order_original_user_credit_expiry」功能後)"""
    member_point_expired_at: Optional[str] = None
    """Member point expiry date, a null value means never expired<br/> (After return_order_revamp feature key on)<br/> 會員點數到期日期, null 表示不會到期 (啟用「return_order_revamp」功能後)"""
    send_notification: Optional[bool] = None
    """Send notification 發送通知"""