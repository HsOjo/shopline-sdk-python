from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.selling_plan_groups import SellingPlanGroups
from shopline_sdk.models.selling_plan_groups_cursor_based import SellingPlanGroupsCursorBased

class Params(BaseModel):
    """查询参数模型"""
    app_id: str
    """The App ID to query."""
    per_page: Optional[int] = None
    """Items per page."""
    page: Optional[int] = None
    """Page number for page based pagination."""
    previous_id: Optional[str] = None
    """The group_id from previous page for cursor based pagination."""

async def call(
    session: aiohttp.ClientSession, params: Optional[Params] = None
) -> SellingPlanGroups:
    """
    List Selling Plan Groups

    Query selling plan groups by app_id.

    Path: GET /selling_plan_groups
    """
    # 构建请求 URL
    url = "selling_plan_groups"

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
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 统一响应解析
        return parse_response(SellingPlanGroups, response_data, operation="GET /selling_plan_groups")