"""Shopline API 数据模型 - BulkDeleteMetafieldBody"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .metafield_value import MetafieldValue


class BulkDeleteMetafieldBody(BaseModel):
    """Payload for updating metafield"""
    id: Optional[str] = None
    namespace: Optional[str] = None
    key: Optional[str] = None