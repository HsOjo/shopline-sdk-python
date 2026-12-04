from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.bulk_media_result import BulkMediaResult
from shopline_sdk.models.public_api_error import PublicApiError


class MediasItemSchema(BaseModel):
    """Item model for medias"""
    client_reference_id: str
    """Caller-generated value used to match this item to its result. It must be unique within this request and is not an idempotency key.
      呼叫端產生的值，用於將此項目與結果配對。 此值在同一請求中必須唯一，且並非冪等鍵。"""
    source: Dict[str, Any]
    """One staged-upload or external-URL image source.
       一個暫存上傳或外部網址圖像來源。"""

class Body(BaseModel):
    """请求体模型"""
    medias: List[MediasItemSchema]
    """Media sources processed independently; each reference must be unique.
       獨立處理的圖像來源；每個參考值必須唯一。"""

class Response(BaseModel):
    """响应体模型"""
    data: Optional[Dict[str, Any]] = None
    error: Optional[PublicApiError] = None
    trace_id: Optional[str] = None

async def call(
    session: aiohttp.ClientSession, body: Body
) -> Response:
    """
    Create Media asynchronously

    Requires the media create permission. Creates Media asynchronously from staged uploads or external public image URLs. client_reference_id must be unique within this request, contain 1-128 letters, digits, underscores, or hyphens, and is correlation data rather than an idempotency key. A valid batch returns HTTP 200 for full success, partial success, or when every item has an item-level error.
     需要圖像建立權限。系統會從暫存上傳或外部公開圖片網址非同步建立圖像。client_reference_id 在同一請求中必須唯一，長度為 1-128 個字元，且只能包含英文字母、數字、底線或連字號；此欄位 僅供關聯結果，並非冪等鍵。有效的批次請求無論全部成功、部分成功，或所有項目皆發生項目層級錯誤， 均回傳 HTTP 200。

    Path: POST /media/bulk
    """
    # 构建请求 URL
    url = "media/bulk"

    # 构建请求头
    headers = {"Content-Type": "application/json"}

    # 构建请求体
    json_data = body.model_dump(exclude_none=True) if body else None

    # 发起 HTTP 请求
    async with session.post(
        url, json=json_data, headers=headers
    ) as response:
        if response.status >= 400:
            error_data = await response.json()
            # 默认错误处理
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 统一响应解析
        return parse_response(Response, response_data, operation="POST /media/bulk")