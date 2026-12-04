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
    """Attributes of the blog post to create."""
    status: Optional[Union[Literal['draft', 'publish'], str]] = None
    """Publication state. draft keeps the post hidden from the storefront; publish makes it publicly visible immediately. Omit to keep the platform default (draft)."""
    category_ids: Optional[List[str]] = None
    """Blog category IDs this post belongs to; entries must be unique. Obtain them from the blog category list endpoint. Omit to leave the post uncategorised."""
    seo_metadatas: Optional[List[Dict[str, Any]]] = None
    """Rows stored for the post's SEO metadata. For seo_title and seo_meta_description, put localized text in value_translations. For seo_meta_keywords, put one comma-separated, non-localized string in value and omit value_translations. Omit the array to create no SEO metadata."""
    link: Optional[Dict[str, Any]] = None
    """SEO url settings for the post page."""
    related_product_ids: Optional[List[str]] = None
    """IDs of products displayed as related on the post page; entries must be unique. Obtain them from the product list endpoint. Omit to show none."""
    title_translations: Dict[str, str]
    """Post title stored per locale, keyed by locale code such as en or zh-hant. These values are written to the localized title map, not the legacy title field. At least one locale must be non-empty; empty locale entries are not stored on create, and a request whose titles are all empty is rejected with 422."""
    content_translations: Optional[Dict[str, str]] = None
    """Post body stored per locale as sanitized HTML, keyed by locale code such as en or zh-hant. These values are written to the localized content map, not the legacy content field. Omit to create an empty post."""

class Body(BaseModel):
    """请求体模型"""
    post: PostSchema
    """Attributes of the blog post to create."""

async def call(
    session: aiohttp.ClientSession, body: Body
) -> BlogPost:
    """
    Create a blog post



    Path: POST /posts
    """
    # 构建请求 URL
    url = "posts"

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
        return parse_response(BlogPost, response_data, operation="POST /posts")