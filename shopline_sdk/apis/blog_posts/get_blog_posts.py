from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.blog_posts import BlogPosts

class Params(BaseModel):
    """查询参数模型"""
    page: Optional[int] = None
    """1-based page number to fetch. Omit for the first page; increase it while keeping every other filter unchanged to walk the result set."""
    per_page: Optional[int] = None
    """Maximum number of blog posts returned per page. Use a small value when only the most recent posts are needed."""
    statuses: Optional[List[Union[Literal['draft', 'publish'], str]]] = Field(default=None, alias="statuses[]")
    """Publication statuses to include. Omit to return both draft and published posts."""
    category_id: Optional[str] = None
    """Return only posts assigned to this blog category. Obtain the ID from the blog category list endpoint. Omit to search every category. Combined with the other filters using AND."""
    query: Optional[str] = None
    """Keyword matched against post titles. Omit to list posts without keyword filtering. Combined with the other filters using AND."""

async def call(
    session: aiohttp.ClientSession, params: Optional[Params] = None
) -> BlogPosts:
    """
    Get blog posts



    Path: GET /posts
    """
    # 构建请求 URL
    url = "posts"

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
        return parse_response(BlogPosts, response_data, operation="GET /posts")