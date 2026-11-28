"""Shopline API 数据模型 - PageSections"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field, RootModel
from typing_extensions import Literal

if TYPE_CHECKING:
    from .page import Page
    from .page_section import PageSection


class PageSections(RootModel):
    root: "List[PageSection]"