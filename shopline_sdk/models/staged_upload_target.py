"""Shopline API 数据模型 - StagedUploadTarget"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .media import Media


class StagedUploadTarget(BaseModel):
    method: Optional[Union[Literal['POST'], str]] = None
    """HTTP method for uploading the file 上傳檔案使用的 HTTP 方法"""
    upload_url: Optional[str] = None
    """Short-lived URL that receives the upload 接收上傳內容的短效網址"""
    resource_url: Optional[str] = None
    """Resource URL used when creating Media 建立圖像時使用的資源網址"""
    content_length: Optional[int] = None
    """Expected file size in bytes 預期的檔案大小（位元組）"""
    expires_at: Optional[str] = None
    """Upload target expiration time 上傳目標到期時間"""
    form_fields: Optional[Dict[str, str]] = None
    """Signed multipart fields for POSTing to upload_url. Copy them unchanged before the final file field.  POST 至 upload_url 的已簽署 multipart 欄位。請原封不動複製，並置於最後的檔案欄位之前。"""