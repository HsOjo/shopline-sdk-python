"""Shopline API 数据模型 - PosWarehouse"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .warehouse import Warehouse


class PosWarehouse(BaseModel):
    id: Optional[str] = None
    """Warehouse’s id 倉庫 id"""
    name: Optional[str] = None
    """Warehouse’s name 倉庫名稱"""