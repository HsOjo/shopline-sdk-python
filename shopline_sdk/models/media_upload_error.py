"""Shopline API 数据模型 - MediaUploadError"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .media import Media


class MediaUploadError(BaseModel):
    error: Optional[List[str]] = None
    """A detailed array of messages of the reason of failure"""