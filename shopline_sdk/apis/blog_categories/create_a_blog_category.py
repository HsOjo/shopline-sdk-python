from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.blog_category import BlogCategory


class PostCategorySchema(BaseModel):
    """Attributes of the blog category to create."""
    seo_keywords: Optional[str] = None
    """Non-localized, comma-separated keywords stored as the category's single seo_keywords value and rendered in its SEO keywords meta tag. Do not create a locale map for this field. Omit to set none."""
    link: Optional[Dict[str, Any]] = None
    """SEO url settings for the category page."""
    name_translations: Dict[str, str]
    """Category name stored per locale, keyed by locale code such as en or zh-hant. These values are written to the localized name map, not the legacy name field. At least one locale must be non-empty; empty locale entries are not stored on create, and a request whose names are all empty is rejected with 422."""
    seo_title_translations: Optional[Dict[str, str]] = None
    """Category page SEO title stored per locale, keyed by locale code. Use this instead of the legacy single-language seo_title field. Omit to fall back to the category name."""
    seo_description_translations: Optional[Dict[str, str]] = None
    """Category page SEO description stored per locale, keyed by locale code. Use this instead of the legacy single-language seo_description field. Omit to set none."""
    banner_media_translations: Optional[Dict[str, Dict[str, Any]]] = None
    """Category banner media per locale, keyed by locale code; requires already uploaded media objects."""

class Body(BaseModel):
    """请求体模型"""
    post_category: PostCategorySchema
    """Attributes of the blog category to create."""

async def call(
    session: aiohttp.ClientSession, body: Body
) -> BlogCategory:
    """
    Create a blog category



    Path: POST /post_categories
    """
    # 构建请求 URL
    url = "post_categories"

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
            # 默认错误处理
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 统一响应解析
        return parse_response(BlogCategory, response_data, operation="POST /post_categories")