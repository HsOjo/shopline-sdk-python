"""Shopline API 数据模型 - BulkMediaResult"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .media import Media
    from .public_api_error import PublicApiError
    from .status import status


class BulkMediaResult(BaseModel):
    client_reference_id: Optional[str] = None
    """Client-provided correlation ID 客戶端提供的關聯 ID"""
    media_id: Optional[str] = None
    """Created Media ID; null when the item fails 建立的圖像 ID；項目失敗時為 null"""
    processing_status: Optional[Union[Literal['PENDING', 'FAILED'], str]] = None
    """Initial processing status 初始處理狀態"""
    processing_error: "Optional[PublicApiError]" = None
    """Item-level error; null when accepted 項目層級錯誤；已接受時為 null"""