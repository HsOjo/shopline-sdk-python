from typing import Any, Dict, List, Optional, Union
import aiohttp
from pydantic import BaseModel, ValidationError, Field
from typing_extensions import Literal

# 导入异常类
from shopline_sdk.exceptions import ShoplineAPIError

# 导入统一响应解析
from shopline_sdk.response_validation import parse_response

# 导入需要的模型
from shopline_sdk.models.custom_code_error import CustomCodeError
from shopline_sdk.models.inventory_transfers import InventoryTransfers

class Params(BaseModel):
    """查询参数模型"""
    page: Optional[int] = None
    """Page number
      頁碼"""
    per_page: Optional[int] = None
    """Number of results per page
      每頁顯示數量"""
    sort_by: Optional[Union[Literal['asc', 'desc'], str]] = None
    """Sorting direction
      排序方式"""
    statuses: Optional[List[Union[Literal['pending', 'transferring', 'completed', 'cancelled', 'removed', 'all'], str]]] = Field(default=None, alias="statuses[]")
    """Inventory transfer statuses
      調撥單狀態"""
    arrival_statuses: Optional[List[Union[Literal['pending', 'partial_received', 'received', 'unknown'], str]]] = Field(default=None, alias="arrival_statuses[]")
    """Inventory transfer arrival statuses
      調撥單到貨狀態"""
    origin_id: Optional[str] = None
    """Origin channel ID
      調出門市 ID"""
    destination_id: Optional[str] = None
    """Destination channel ID
      調入門市 ID"""
    origin_warehouse_id: Optional[str] = None
    """Origin warehouse ID
      調出倉庫 ID"""
    destination_warehouse_id: Optional[str] = None
    """Destination warehouse ID
      調入倉庫 ID"""
    start_date: Optional[str] = None
    """Created after date
      建立時間起始日"""
    end_date: Optional[str] = None
    """Created before date
      建立時間終止日"""
    updated_after: Optional[str] = None
    """Updated at or after date
      更新時間晚於"""
    number: Optional[str] = None
    """Inventory transfer number
      調撥單單號"""
    type: Optional[Union[Literal['normal', 'request'], str]] = None
    """Inventory transfer type
      調撥單類型"""
    previous_id: Optional[str] = None
    """The last ID from previous request
      上一筆的調撥單 ID"""

async def call(
    session: aiohttp.ClientSession, params: Optional[Params] = None
) -> InventoryTransfers:
    """
    Get inventory transfers

    Get inventory transfers
    取得調撥單

    Path: GET /pos/inventory_transfers
    """
    # 构建请求 URL
    url = "pos/inventory_transfers"

    # 构建查询参数
    query_params = {}
    if params:
        params_dict = params.model_dump(exclude_none=True, by_alias=True)
        for key, value in params_dict.items():
            if value is not None:
                query_params[key] = value

    # 构建请求头
    headers = {"Content-Type": "application/json"}

    # 发起 HTTP 请求
    async with session.get(
        url, params=query_params, headers=headers
    ) as response:
        if response.status >= 400:
            error_data = await response.json()
            if response.status == 403:
                error = CustomCodeError(**error_data)
                raise ShoplineAPIError(
                    status_code=403,
                    error=error
                )
            if response.status == 422:
                error = CustomCodeError(**error_data)
                raise ShoplineAPIError(
                    status_code=422,
                    error=error
                )
            if response.status == 500:
                error = CustomCodeError(**error_data)
                raise ShoplineAPIError(
                    status_code=500,
                    error=error
                )
            # 默认错误处理
            raise ShoplineAPIError(
                status_code=response.status,
                error=error_data
            )
        response_data = await response.json()

        # 统一响应解析
        return parse_response(InventoryTransfers, response_data, operation="GET /pos/inventory_transfers")