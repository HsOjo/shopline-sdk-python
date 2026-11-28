"""Shopline API 数据模型 - InventoryTransfer"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .agent import Agent
    from .channel import Channel
    from .inventory_transfer_item import InventoryTransferItem
    from .merchant import Merchant
    from .pos_agent import PosAgent
    from .pos_channel import PosChannel
    from .pos_staff import PosStaff
    from .pos_warehouse import PosWarehouse
    from .staff import Staff
    from .warehouse import Warehouse
    from .status import status


class InventoryTransfer(BaseModel):
    id: Optional[str] = None
    """Inventory transfer ID 調撥單 ID"""
    number: Optional[str] = None
    """Inventory transfer number 調撥單號"""
    status: Optional[Union[Literal['pending', 'transferring', 'completed', 'cancelled', 'removed'], str]] = None
    """Status 調撥單狀態"""
    arrival_status: Optional[Union[Literal['pending', 'partial_received', 'received', 'unknown'], str]] = None
    """Arrival status 到貨狀態"""
    delivery_date: Optional[str] = None
    """Delivery date 調撥日期"""
    merchant_id: Optional[str] = None
    """Merchant ID 商家 ID"""
    note: Optional[str] = None
    """Note 備註"""
    type: Optional[Union[Literal['normal', 'request'], str]] = None
    """Type 類型"""
    items: "Optional[List[InventoryTransferItem]]" = None
    origin: "Optional[PosChannel]" = None
    """Origin channel 調出門市"""
    destination: "Optional[PosChannel]" = None
    """Destination channel 調入門市"""
    origin_warehouse: "Optional[PosWarehouse]" = None
    """Origin warehouse 調出倉庫"""
    destination_warehouse: "Optional[PosWarehouse]" = None
    """Destination warehouse 調入倉庫"""
    issuer: "Optional[Union[PosStaff, PosAgent]]" = None
    """Issuer 調出人員"""
    receiver: "Optional[Union[PosStaff, PosAgent]]" = None
    """Receiver 調入人員"""
    has_removed_items: Optional[bool] = None
    """Has removed items 是否包含被移除的商品"""
    created_at: Optional[str] = None
    """Created at 建立時間"""
    updated_at: Optional[str] = None
    """Updated at 更新時間"""