"""Shopline API 数据模型 - PublicApiError"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal


class PublicApiError(BaseModel):
    code: str
    """Machine-readable error code 機器可讀的錯誤代碼"""
    message: str
    """Human-readable error message 人類可讀的錯誤訊息"""