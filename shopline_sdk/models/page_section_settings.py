"""Shopline API 数据模型 - PageSectionSettings"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .page import Page
    from .page_block_settings import PageBlockSettings
    from .page_section import PageSection
    from .settings import Settings



class Schema_SettingsConfig(BaseModel):
    """Configuration model for schema_settings"""
    settings: Optional[Dict[str, Union[str, float, int, bool, List[Any], Dict[str, Any]]]] = None
    """The settings of the schema Section的結構設定"""
    blocks: "Optional[Dict[str, PageBlockSettings]]" = None
    """The blocks included in the section Section內包含的blocks"""
    blocks_order: Optional[List[str]] = None
    """The blocks order in the section Section的blocks的排列次序"""

class PageSectionSettings(BaseModel):
    id: Optional[str] = None
    """The ID of the section defined by developer 由開發人員定義的Section ID"""
    type: Optional[Union[Literal['global', 'category', 'custom-liquid', 'gallery', 'image-with-text', 'instagram', 'product-list-slider', 'product-list', 'product-text', 'slideshow', 'subscription', 'text', 'video'], str]] = None
    """The type of the section Section的類別"""
    custom_name: Optional[str] = None
    """The custom display name of the section Section 的自訂顯示名稱"""
    schema_settings: Optional[Union[Schema_SettingsConfig, List[Schema_SettingsConfig]]] = None
    """The schema of the section Section的結構"""
    children: Optional[List[str]] = None
    """The children of the section Section的子Section"""