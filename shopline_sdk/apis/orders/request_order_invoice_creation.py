from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.request_invoice_creation_error_response import RequestInvoiceCreationErrorResponse
from shopline_sdk.models.request_invoice_creation_response import RequestInvoiceCreationResponse

class Body(BaseModel):
    """请求体模型"""
    invoice_remark: Optional[str] = None
    """Optional invoice remark used only during invoice creation. Only Chinese characters, English letters, digits, and spaces are accepted.
       僅於本次開票使用的選填備註，只接受中英數和空白。"""

async def call(
    session: aiohttp.ClientSession, orderId: str, body: Optional[Body] = None
) -> RequestInvoiceCreationResponse:
    """
    Request Order Invoice Creation

    Triggers SHOPLINE to create an invoice for an order through the merchant's configured invoice provider. An optional runtime-only invoice remark can be included.
     透過商家設定的發票服務商觸發 SHOPLINE 為訂單開立發票，並可選填僅供本次開票使用的發票備註。


    Path: POST /orders/{orderId}/request_invoice_creation
    """
    # 构建请求 URL
    url = f"orders/{orderId}/request_invoice_creation"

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
                error = RequestInvoiceCreationErrorResponse(**error_data)
                raise ShoplineAPIError(
                    status_code=404,
                    error=error
                )
            if response.status == 409:
                error = RequestInvoiceCreationErrorResponse(**error_data)
                raise ShoplineAPIError(
                    status_code=409,
                    error=error
                )
            if response.status == 422:
                error = RequestInvoiceCreationErrorResponse(**error_data)
                raise ShoplineAPIError(
                    status_code=422,
                    error=error
                )
            if response.status == 423:
                error = RequestInvoiceCreationErrorResponse(**error_data)
                raise ShoplineAPIError(
                    status_code=423,
                    error=error
                )
            if response.status == 429:
                error = RequestInvoiceCreationErrorResponse(**error_data)
                raise ShoplineAPIError(
                    status_code=429,
                    error=error
                )
            if response.status == 500:
                error = RequestInvoiceCreationErrorResponse(**error_data)
                raise ShoplineAPIError(
                    status_code=500,
                    error=error
                )
            if response.status == 503:
                error = RequestInvoiceCreationErrorResponse(**error_data)
                raise ShoplineAPIError(
                    status_code=503,
                    error=error
                )
            # 默认错误处理
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 统一响应解析
        return parse_response(RequestInvoiceCreationResponse, response_data, operation="POST /orders/{orderId}/request_invoice_creation")