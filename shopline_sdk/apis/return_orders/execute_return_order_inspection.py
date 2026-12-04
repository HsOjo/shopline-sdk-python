from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.not_found_error import NotFoundError
from shopline_sdk.models.server_error import ServerError
from shopline_sdk.models.unprocessable_entity_error import UnprocessableEntityError


class ItemsItemSchema(BaseModel):
    """Item model for items"""
    id: str
    """Order Item ID
      商品項目ID"""
    inspect_accepted_quantity: float
    """Quantity successfully inspected
      驗貨成功數量"""
    revert_fulfillment_quantity: Optional[float] = None
    """Quantity to restock
      回補庫存數量"""
    inspect_remark: Optional[str] = None
    """Inspection remark
      驗貨備註"""

class Body(BaseModel):
    """请求体模型"""
    items: List[ItemsItemSchema]
    """Array of order items to inspect"""

class Response(BaseModel):
    """响应体模型"""
    id: Optional[str] = None
    inspect_status: Optional[str] = None

async def call(
    session: aiohttp.ClientSession, id: str, body: Body
) -> Response:
    """
    Execute return order inspection

    Execute return order inspection
    退貨單執行驗貨

    Path: POST /return_orders/{id}/inspection
    """
    # 构建请求 URL
    url = f"return_orders/{id}/inspection"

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
            if response.status == 404:
                error = NotFoundError(**error_data)
                raise ShoplineAPIError(
                    status_code=404,
                    error=error
                )
            if response.status == 422:
                error = UnprocessableEntityError(**error_data)
                raise ShoplineAPIError(
                    status_code=422,
                    error=error
                )
            if response.status == 500:
                error = ServerError(**error_data)
                raise ShoplineAPIError(
                    status_code=500,
                    error=error
                )
            # 默认错误处理
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 统一响应解析
        return parse_response(Response, response_data, operation="POST /return_orders/{id}/inspection")