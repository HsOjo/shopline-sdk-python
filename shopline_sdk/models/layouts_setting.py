"""Shopline API 数据模型 - LayoutsSetting"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .global_section_settings import GlobalSectionSettings
    from .settings import Settings


class LayoutsSetting(BaseModel):
    announcement: "Optional[GlobalSectionSettings]" = None
    header: "Optional[GlobalSectionSettings]" = None
    footer: "Optional[GlobalSectionSettings]" = None