"""Shopline API 数据模型 - Webhooks"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .paginatable import Paginatable
    from .webhook import Webhook


class Webhooks(BaseModel):
    items: "Optional[List[Webhook]]" = None
    pagination: "Optional[Paginatable]" = None