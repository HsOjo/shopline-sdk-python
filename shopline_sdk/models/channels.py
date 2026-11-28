"""Shopline API 数据模型 - Channels"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .channel import Channel
    from .paginatable import Paginatable


class Channels(BaseModel):
    pagination: "Optional[Paginatable]" = None
    items: "Optional[List[Channel]]" = None