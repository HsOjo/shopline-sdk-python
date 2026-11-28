"""Shopline API 数据模型 - StagedUploadResult"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .public_api_error import PublicApiError
    from .staged_upload_target import StagedUploadTarget


class StagedUploadResult(BaseModel):
    client_reference_id: Optional[str] = None
    """Client-provided correlation ID 客戶端提供的關聯 ID"""
    upload: "Optional[StagedUploadTarget]" = None
    """Upload target; null when the item fails 上傳目標；項目失敗時為 null"""
    error: "Optional[PublicApiError]" = None
    """Item-level error; null when a target is created 項目層級錯誤；成功建立目標時為 null"""