from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.media_processing import MediaProcessing
from shopline_sdk.models.public_api_error import PublicApiError

class Params(BaseModel):
    """查询参数模型"""
    ids: List[str] = Field(alias="ids[]")

class Response(BaseModel):
    """响应体模型"""
    data: Optional[Dict[str, Any]] = None
    error: Optional[PublicApiError] = None
    trace_id: Optional[str] = None

async def call(
    session: aiohttp.ClientSession, params: Optional[Params] = None
) -> Response:
    """
    Query Media processing status

    Requires the media index permission. Returns one result per requested Media ID in request order. Missing, removed, and foreign-owned IDs all return the same non-disclosing MEDIA_NOT_FOUND result. PENDING and PROCESSING are non-terminal; READY, FAILED, and MEDIA_NOT_FOUND are terminal. Images and alt_translations are returned only for READY Media.
     需要圖像查詢權限。系統會依照請求中的 Media ID 順序回傳結果。不存在、已移除或屬於其他商店的 ID 均回傳不洩露資訊的 MEDIA_NOT_FOUND。PENDING 與 PROCESSING 為非終止狀態；READY、FAILED 與 MEDIA_NOT_FOUND 為終止狀態。僅 READY 狀態的圖像會回傳 images 與 alt_translations。

    Path: GET /media
    """
    # 构建请求 URL
    url = "media"

    # 构建查询参数
    query_params = {}
    if params:
        params_dict = params.model_dump(exclude_none=True, by_alias=True)
        for key, value in params_dict.items():
            if value is not None:
                query_params[key] = value

    # 构建请求头
    headers = {"Content-Type": "application/json"}

    # 发起 HTTP 请求
    async with session.get(
        url, params=query_params, headers=headers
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
        return parse_response(Response, response_data, operation="GET /media")