"""Shopline API 数据模型 - Taggable"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field, RootModel
from typing_extensions import Literal


class Taggable(RootModel):
    root: List[str]