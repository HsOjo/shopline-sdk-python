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
from shopline_sdk.models.selling_plan_group import SellingPlanGroup
from shopline_sdk.models.selling_plan_group_resource import SellingPlanGroupResource

class Body(BaseModel):
    """请求体模型"""
    app_id: str
    """The ID of the app that owns the selling plan group."""
    name: str
    """Name of the selling plan group. Max 100 characters."""
    description: Optional[str] = None
    """Description of the selling plan group."""
    selling_plans: List[SellingPlan]
    """The selling plans to create for this group. Max 1 selling plan per group."""
    resources: Optional[List[SellingPlanGroupResource]] = None
    """The products and variants to associate with this selling plan group. <br/> Max 20 products per group, Max 100 variants (sku_ids) total per group."""

async def call(
    session: aiohttp.ClientSession, body: Body
) -> SellingPlanGroup:
    """
    Create Selling Plan Group



    Path: POST /selling_plan_groups
    """
    # 构建请求 URL
    url = "selling_plan_groups"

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
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 统一响应解析
        return parse_response(SellingPlanGroup, response_data, operation="POST /selling_plan_groups")