"""Shopline API 数据模型 - PosStaff"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .staff import Staff
    from .status import status


class PosStaff(BaseModel):
    id: Optional[str] = None
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[str] = None
    merchant_id: Optional[str] = None
    alias_name: Optional[str] = None
    channel_ids: Optional[List[str]] = None
    type: Optional[str] = None
    pin_code: Optional[str] = None
    is_working: Optional[bool] = None
    working_hour: Optional[float] = None