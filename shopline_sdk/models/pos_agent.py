"""Shopline API 数据模型 - PosAgent"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .agent import Agent
    from .merchant import Merchant
    from .staff import Staff
    from .status import status


class PosAgent(BaseModel):
    id: Optional[str] = None
    """Id of the agent 員工ID"""
    email: Optional[str] = None
    """Email of the agent 員工電郵"""
    name: Optional[str] = None
    """Name of the agent 員工名稱"""
    phone: Optional[str] = None
    """Phone of the agent 員工電話號碼"""
    merchant_id: Optional[str] = None
    """Merchant ID of the agent 員工商家ID"""
    status: Optional[str] = None
    """Status of the agent 員工狀態"""
    alias_name: Optional[str] = None
    """Alias name of the agent 員工別名"""
    channel_ids: Optional[List[str]] = None
    """Staff's store IDs 員工所有的門市"""
    type: Optional[str] = None
    """Type of the agent 員工類型"""
    pin_code: Optional[str] = None
    """Pin code of the agent 員工密碼"""