"""Shopline API 数据模型 - BlogPosts"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .blog_post import BlogPost
    from .paginatable import Paginatable


class BlogPosts(BaseModel):
    items: "Optional[List[BlogPost]]" = None
    pagination: "Optional[Paginatable]" = None