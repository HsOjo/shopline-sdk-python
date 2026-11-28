"""Shopline API 数据模型 - UpdateProductReviewCommentBody"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .product import Product
    from .product_review_comment import ProductReviewComment
    from .status import status


class UpdateProductReviewCommentBody(BaseModel):
    """Payload for updating product review comment"""
    user_name: Optional[str] = None
    status: Optional[str] = None
    score: Optional[int] = None
    comment: Optional[str] = None
    media_ids: Optional[List[str]] = None
    """Array of media ids 媒體id陣列"""