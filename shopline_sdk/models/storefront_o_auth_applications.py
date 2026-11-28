"""Shopline API 数据模型 - StorefrontOAuthApplications"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .storefront_o_auth_application import StorefrontOAuthApplication


class StorefrontOAuthApplications(BaseModel):
    items: "Optional[List[StorefrontOAuthApplication]]" = None