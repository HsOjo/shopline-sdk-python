from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

class Response(BaseModel):
    """响应体模型"""
    code: Optional[int] = None
    message: Optional[str] = None

async def call(
    session: aiohttp.ClientSession, group_id: str
) -> Response:
    """
    Delete Selling Plan Group



    Path: DELETE /selling_plan_groups/{group_id}
    """
    # 构建请求 URL
    url = f"selling_plan_groups/{group_id}"

    # 构建请求头
    headers = {"Content-Type": "application/json"}

    # 发起 HTTP 请求
    async with session.delete(
        url, headers=headers
    ) as response:
        if response.status >= 400:
            error_data = await response.json()
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 验证并返回响应数据
        return Response(**response_data)