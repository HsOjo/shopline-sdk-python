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

class Body(BaseModel):
    """请求体模型"""
    next_billing_at: str
    """Next billing date. Must be a future ISO datetime aligned to the hour in UTC (minutes and seconds must be 0)
      下次產單日期，須為未來 UTC 時間且對齊整點（分鐘／秒必須為 0）"""

async def call(
    session: aiohttp.ClientSession, id: str, body: Optional[Body] = None
) -> ProductSubscriptionUpdateResponse:
    """
    Update Product Subscription Next Billing At

    To update the next billing date of a specific product subscription with its ID. The date must be a future UTC time aligned to the hour (minutes and seconds must be 0). This endpoint does not check the subscription's current status before applying the change. This only affects the immediately next billing cycle — once that cycle's order is placed, Core recalculates next_billing_at to 10:00 (merchant local time) plus the subscription's duration, so the caller should re-align periodically rather than expect a one-time fix.
     使用定期購ID修改指定定期購的下次產單日期。時間須為未來 UTC 時間且對齊整點（分鐘／秒必須為 0）。 此端點不會預先檢查訂閱目前的狀態。此設定只影響下一期產單，待該期訂單產生後，Core 會把 next_billing_at 重新計算成商戶當地時間 10:00 加上訂閱週期長度，因此呼叫端需要定期校正， 而不是呼叫一次就永久對齊。

    Path: PUT /product_subscriptions/{id}/update_next_billing_at
    """
    # 构建请求 URL
    url = f"product_subscriptions/{id}/update_next_billing_at"

    # 构建请求头
    headers = {"Content-Type": "application/json"}

    # 构建请求体
    json_data = body.model_dump(exclude_none=True) if body else None

    # 发起 HTTP 请求
    async with session.put(
        url, json=json_data, headers=headers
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
        return parse_response(ProductSubscriptionUpdateResponse, response_data, operation="PUT /product_subscriptions/{id}/update_next_billing_at")