from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.blog_post import BlogPost


class PostSchema(BaseModel):
    """Blog post fields to update; at least one must be sent and omitted fields are left unchanged."""
    status: Optional[Union[Literal['draft', 'publish'], str]] = None
    """New publication state. draft hides the post from the storefront; publish makes it publicly visible immediately."""
    category_ids: Optional[List[str]] = None
    """Blog category IDs this post belongs to; entries must be unique. Replaces the current assignment entirely, so send the full list including categories to keep."""
    seo_metadatas: Optional[List[Dict[str, Any]]] = None
    """SEO metadata rows. Replaces the current set of keys, so fetch the post first and include every key to keep. For each re-sent key, value_translations merges by locale: sent locales overwrite and omitted locales remain. Use value_translations for seo_title and seo_meta_description, but value for the non-localized seo_meta_keywords list."""
    link: Optional[Dict[str, Any]] = None
    """SEO url settings for the post page. Changing url_link changes the public post URL and releases the old one."""
    related_product_ids: Optional[List[str]] = None
    """IDs of products displayed as related on the post page; entries must be unique. Replaces the current list entirely."""
    title_translations: Optional[Dict[str, str]] = None
    """Post title stored per locale, keyed by locale code such as en or zh-hant. A sent locale overwrites that locale; omitted locales keep their current title. An empty string clears one locale; the update is rejected if the resulting post has no non-empty title."""
    content_translations: Optional[Dict[str, str]] = None
    """Post body stored per locale as sanitized HTML, keyed by locale code such as en or zh-hant. A sent locale replaces that locale's whole body; omitted locales remain unchanged and an empty string clears the sent locale."""

class Body(BaseModel):
    """请求体模型"""
    post: PostSchema
    """Blog post fields to update; at least one must be sent and omitted fields are left unchanged."""

async def call(
    session: aiohttp.ClientSession, id: str, body: Body
) -> BlogPost:
    """
    Update a blog post



    Path: PUT /posts/{id}
    """
    # 构建请求 URL
    url = f"posts/{id}"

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
        return parse_response(BlogPost, response_data, operation="PUT /posts/{id}")