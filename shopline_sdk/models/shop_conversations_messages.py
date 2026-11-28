"""Shopline API 数据模型 - ShopConversationsMessages"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .shop_conversation import ShopConversation
    from .shop_conversations import ShopConversations
    from .shop_conversations_message import ShopConversationsMessage


class ShopConversationsMessages(BaseModel):
    total: Optional[int] = None
    """Total Number 總筆數"""
    limit: Optional[int] = None
    """Numbers of Shop Messages 顯示筆數"""
    items: "Optional[List[ShopConversationsMessage]]" = None