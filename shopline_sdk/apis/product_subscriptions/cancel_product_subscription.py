from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.forbidden_error import ForbiddenError
from shopline_sdk.models.not_found_error import NotFoundError
from shopline_sdk.models.product_subscription_update_error_response import ProductSubscriptionUpdateErrorResponse
from shopline_sdk.models.product_subscription_update_response import ProductSubscriptionUpdateResponse
from shopline_sdk.models.unauthorized_error import UnauthorizedError

async def call(
    session: aiohttp.ClientSession, id: str
) -> ProductSubscriptionUpdateResponse:
    """
    Cancel Product Subscription

    To cancel a specific product subscription with its ID, stopping all future billing. This action is idempotent and does not accept any request body.
     使用定期購ID取消指定定期購，停止後續產單／扣款。此操作為 idempotent，不收任何參數。

    Path: PATCH /product_subscriptions/{id}/cancel
    """
    # 构建请求 URL
    url = f"product_subscriptions/{id}/cancel"

    # 构建请求头
    headers = {"Content-Type": "application/json"}

    # 发起 HTTP 请求
    async with session.patch(
        url, headers=headers
    ) as response:
        if response.status >= 400:
            error_data = await response.json()
            if response.status == 401:
                error = UnauthorizedError(**error_data)
                raise ShoplineAPIError(
                    status_code=401,
                    error=error
                )
            if response.status == 403:
                error = ForbiddenError(**error_data)
                raise ShoplineAPIError(
                    status_code=403,
                    error=error
                )
            if response.status == 404:
                error = NotFoundError(**error_data)
                raise ShoplineAPIError(
                    status_code=404,
                    error=error
                )
            if response.status == 422:
                error = ProductSubscriptionUpdateErrorResponse(**error_data)
                raise ShoplineAPIError(
                    status_code=422,
                    error=error
                )
            # 默认错误处理
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 统一响应解析
        return parse_response(ProductSubscriptionUpdateResponse, response_data, operation="PATCH /product_subscriptions/{id}/cancel")