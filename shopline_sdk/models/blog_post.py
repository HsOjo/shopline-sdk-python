"""Shopline API 数据模型 - BlogPost"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .blog_category import BlogCategory
    from .category import Category
    from .status import status



class Seo_MetadatasItem(BaseModel):
    """Item model for seo_metadatas"""
    key: Optional[str] = None
    """SEO metadata key. Common keys are seo_title, seo_meta_description, and seo_meta_keywords."""
    value: Optional[str] = None
    """Single stored value. For seo_meta_keywords this is the canonical, non-localized comma-separated keyword list. Legacy single-language SEO title/description values are intentionally not exposed as post fields."""
    value_translations: Optional[Dict[str, str]] = None
    """Stored values per locale, keyed by locale code. This is the canonical Open API representation for seo_title and seo_meta_description."""

class BlogPost(BaseModel):
    id: Optional[str] = None
    """Blog post UUID/hex ID or legacy WordPress numeric ID, usable as input to the other blog post endpoints."""
    status: Optional[Union[Literal['draft', 'publish'], str]] = None
    """Publication state. draft is hidden from the storefront; publish is publicly visible."""
    created_at: Optional[str] = None
    """ISO-8601 timestamp of when the post was created, in UTC."""
    updated_at: Optional[str] = None
    """ISO-8601 timestamp of the last update to the post, in UTC."""
    seo_metadatas: Optional[List[Seo_MetadatasItem]] = None
    """Stored SEO metadata rows. Localized seo_title and seo_meta_description values are in value_translations; non-localized seo_meta_keywords are in value."""
    thumbnail_info: Optional[Dict[str, Any]] = None
    """Thumbnail media of the post as stored by the media service; null when the post has no thumbnail."""
    link: Optional[Dict[str, Any]] = None
    """SEO url settings of the post, including its url_link slug; null when none is set."""
    categories: "Optional[List[BlogCategory]]" = None
    """Blog categories this post is assigned to."""
    related_product_ids: Optional[List[str]] = None
    """IDs of products displayed as related on the post page."""
    title_translations: Optional[Dict[str, str]] = None
    """Stored post title per locale, keyed by locale code. The legacy single-language title field is intentionally not exposed."""
    content_translations: Optional[Dict[str, str]] = None
    """Stored post body per locale as HTML, keyed by locale code. The legacy single-language content field is intentionally not exposed. Can be very large."""