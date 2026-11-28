"""Shopline API 数据模型 - retail_status"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .status import status


class retail_status(BaseModel):
    """The status that will be applied on the products to the retail store.  更新商品狀態至實體店。"""
    value: Literal['active', 'draft']
    """Enum values: active, draft"""