"""Shopline API 数据模型 - MemberPoints"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .member_point import MemberPoint
    from .paginatable import Paginatable


class MemberPoints(BaseModel):
    items: "Optional[List[MemberPoint]]" = None
    pagination: "Optional[Paginatable]" = None