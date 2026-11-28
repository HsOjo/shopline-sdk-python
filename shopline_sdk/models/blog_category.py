"""Shopline API 数据模型 - BlogCategory"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .category import Category
    from .status import status


class BlogCategory(BaseModel):
    id: Optional[str] = None
    """Blog category ID, usable as input to the other blog category endpoints and as the category_id filter when listing posts."""
    posts_count: Optional[int] = None
    """Number of blog posts currently assigned to this category."""
    status: Optional[Union[Literal['active', 'removed'], str]] = None
    """Lifecycle state of the category. active is in use; removed has been deleted."""
    seo_keywords: Optional[str] = None
    """Stored non-localized, comma-separated keywords rendered in the category page's SEO keywords meta tag."""
    created_at: Optional[str] = None
    """ISO-8601 timestamp of when the category was created, in UTC."""
    updated_at: Optional[str] = None
    """ISO-8601 timestamp of the last update to the category, in UTC."""
    name_translations: Optional[Dict[str, str]] = None
    """Stored category name per locale, keyed by locale code. The legacy single-language name field is intentionally not exposed."""
    seo_title_translations: Optional[Dict[str, str]] = None
    """Stored category page SEO title per locale, keyed by locale code. The legacy single-language seo_title field is intentionally not exposed."""
    seo_description_translations: Optional[Dict[str, str]] = None
    """Stored category page SEO description per locale, keyed by locale code. The legacy single-language seo_description field is intentionally not exposed."""
    banner_media_translations: Optional[Dict[str, Dict[str, Any]]] = None
    """Category banner media per locale, keyed by locale code; a locale is null when it has no banner."""
    link: Optional[Dict[str, Any]] = None
    """SEO url settings of the category, including its url_link slug; null when none is set."""