"""Shopline API 数据模型 - RequestInvoiceCreationResponse"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .invoice import Invoice


class RequestInvoiceCreationResponse(BaseModel):
    data: "Invoice"
    error: Dict[str, Any]
    trace_id: str