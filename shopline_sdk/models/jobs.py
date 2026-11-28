"""Shopline API 数据模型 - Jobs"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .job import Job
    from .paginatable import Paginatable


class Jobs(BaseModel):
    items: "Optional[List[Job]]" = None
    pagination: "Optional[Paginatable]" = None