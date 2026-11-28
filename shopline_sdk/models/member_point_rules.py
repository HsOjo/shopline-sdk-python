"""Shopline API 数据模型 - MemberPointRules"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field, RootModel
from typing_extensions import Literal

if TYPE_CHECKING:
    from .member_point import MemberPoint
    from .member_point_rule import MemberPointRule


class MemberPointRules(RootModel):
    root: "List[MemberPointRule]"