"""Shopline API 数据模型 - MediaProcessing"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .media import Media
    from .public_api_error import PublicApiError
    from .status import status



class ImagesConfig(BaseModel):
    """Configuration model for images"""
    original: Optional[Dict[str, Any]] = None
    """Original processed image metadata and CDN location 處理後原始圖像的中繼資料及 CDN 位置"""

class MediaProcessing(BaseModel):
    id: Optional[str] = None
    """Media ID 圖像 ID"""
    client_reference_id: Optional[str] = None
    """Client-provided correlation ID 客戶端提供的關聯 ID"""
    processing_status: Optional[Union[Literal['PENDING', 'PROCESSING', 'READY', 'FAILED', 'MEDIA_NOT_FOUND'], str]] = None
    """Current processing status 目前的處理狀態"""
    processing_error: "Optional[PublicApiError]" = None
    """Processing error; null when no error exists 處理錯誤；無錯誤時為 null"""
    images: Optional[Union[ImagesConfig, List[ImagesConfig]]] = None
    """Present only when processing_status is READY 僅在 processing_status 為 READY 時回傳"""
    alt_translations: Optional[Dict[str, Any]] = None
    """Present only when processing_status is READY 僅在 processing_status 為 READY 時回傳"""