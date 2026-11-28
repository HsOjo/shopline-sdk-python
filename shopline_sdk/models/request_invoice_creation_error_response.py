"""Shopline API 数据模型 - RequestInvoiceCreationErrorResponse"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .invoice import Invoice



class ErrorConfig(BaseModel):
    """Configuration model for error"""
    code: str
    message: str

class RequestInvoiceCreationErrorResponse(BaseModel):
    data: Dict[str, Any]
    error: ErrorConfig
    trace_id: str