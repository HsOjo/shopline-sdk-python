"""Shopline API 数据模型 - BlogCategories"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .blog_category import BlogCategory
    from .category import Category


class BlogCategories(BaseModel):
    items: "Optional[List[BlogCategory]]" = None