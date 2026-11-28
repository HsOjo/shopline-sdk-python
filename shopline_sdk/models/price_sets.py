"""Shopline API 数据模型 - PriceSets"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .price_set import PriceSet


class PriceSets(BaseModel):
    items: "Optional[List[PriceSet]]" = None