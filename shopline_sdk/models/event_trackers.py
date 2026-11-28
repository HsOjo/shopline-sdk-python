"""Shopline API 数据模型 - EventTrackers"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .event_tracker import EventTracker
    from .paginatable import Paginatable


class EventTrackers(BaseModel):
    items: "Optional[List[EventTracker]]" = None
    pagination: "Optional[Paginatable]" = None