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
    """Blog category fields to update; at least one must be sent and omitted fields are left unchanged."""
    seo_keywords: Optional[str] = None
    """Non-localized, comma-separated keywords stored as the category's single seo_keywords value. Replaces the current value; send an empty string to clear it. Do not create a locale map for this field."""
    link: Optional[Dict[str, Any]] = None
    """SEO url settings for the category page. Changing url_link changes the public category URL and releases the old slug."""
    name_translations: Optional[Dict[str, str]] = None
    """Category name stored per locale, keyed by locale code such as en or zh-hant. A sent locale overwrites that locale; omitted locales keep their current name. Use an empty string to clear one locale; the update is rejected if the resulting category has no non-empty name."""
    seo_title_translations: Optional[Dict[str, str]] = None
    """Category page SEO title stored per locale, keyed by locale code. A sent locale overwrites that locale; omitted locales are unchanged and an empty string clears the sent locale. Never send legacy seo_title."""
    seo_description_translations: Optional[Dict[str, str]] = None
    """Category page SEO description stored per locale, keyed by locale code. A sent locale overwrites that locale; omitted locales are unchanged and an empty string clears the sent locale. Never send legacy seo_description."""
    banner_media_translations: Optional[Dict[str, Dict[str, Any]]] = None
    """Category banner media per locale, keyed by locale code; requires already uploaded media objects."""

class Body(BaseModel):
    """请求体模型"""
    post_category: PostCategorySchema
    """Blog category fields to update; at least one must be sent and omitted fields are left unchanged."""

async def call(
    session: aiohttp.ClientSession, id: str, body: Body
) -> BlogCategory:
    """
    Update a blog category



    Path: PUT /post_categories/{id}
    """
    # 构建请求 URL
    url = f"post_categories/{id}"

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
            # 默认错误处理
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 统一响应解析
        return parse_response(BlogCategory, response_data, operation="PUT /post_categories/{id}")