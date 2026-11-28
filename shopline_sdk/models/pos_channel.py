"""Shopline API 数据模型 - PosChannel"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .channel import Channel


class PosChannel(BaseModel):
    id: Optional[str] = None
    name: Optional[Dict[str, str]] = None
    warehouse_id: Optional[str] = None