from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.selling_plan import SellingPlan

class Body(BaseModel):
    """请求体模型"""
    name: Optional[str] = None
    """Name of the selling plan group. Max 100 characters."""
    description: Optional[str] = None
    """Description of the selling plan group."""
    selling_plans: Optional[List[SellingPlan]] = None
    """The selling plans to update for this group. Max 1 selling plan per group."""
    remove_selling_plan_ids: Optional[List[str]] = None
    """The IDs of the selling plans to remove from the group."""

class Response(BaseModel):
    """响应体模型"""
    code: Optional[int] = None
    message: Optional[str] = None

async def call(
    session: aiohttp.ClientSession, group_id: str, body: Body
) -> Response:
    """
    Update Selling Plan Group



    Path: PATCH /selling_plan_groups/{group_id}
    """
    # 构建请求 URL
    url = f"selling_plan_groups/{group_id}"

    # 构建请求头
    headers = {"Content-Type": "application/json"}

    # 构建请求体
    json_data = body.model_dump(exclude_none=True) if body else None

    # 发起 HTTP 请求
    async with session.patch(
        url, json=json_data, headers=headers
    ) as response:
        if response.status >= 400:
            error_data = await response.json()
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 统一响应解析
        return parse_response(Response, response_data, operation="PATCH /selling_plan_groups/{group_id}")