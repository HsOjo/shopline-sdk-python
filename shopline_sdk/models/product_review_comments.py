"""Shopline API 数据模型 - ProductReviewComments"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .paginatable import Paginatable
    from .product import Product
    from .product_review_comment import ProductReviewComment


class ProductReviewComments(BaseModel):
    items: "Optional[List[ProductReviewComment]]" = None
    pagination: "Optional[Paginatable]" = None