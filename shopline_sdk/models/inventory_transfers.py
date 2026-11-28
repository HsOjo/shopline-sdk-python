"""Shopline API 数据模型 - InventoryTransfers"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .inventory_transfer import InventoryTransfer
    from .paginatable import Paginatable


class InventoryTransfers(BaseModel):
    pagination: "Optional[Paginatable]" = None
    items: "Optional[List[InventoryTransfer]]" = None
    removed_item_ids: Optional[List[str]] = None
    """Removed inventory transfer IDs 被移除的調撥單 ID"""