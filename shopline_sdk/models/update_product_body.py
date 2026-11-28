"""Shopline API 数据模型 - UpdateProductBody"""

from typing import Any, Dict, List, Optional, Union
from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
from typing_extensions import Literal

if TYPE_CHECKING:
    from .category import Category
    from .product import Product
    from .product_variation import ProductVariation
    from .tax import Tax
    from .translatable import Translatable
    from .status import status



class Variant_Custom_Type_TranslationsItem(BaseModel):
    """Item model for variant_custom_type_translations"""
    name_translations: "Optional[Translatable]" = None
    type: Optional[str] = None


class Feed_VariationsConfig(BaseModel):
    """Configuration model for feed_variations"""
    color: Optional[Union[Union[Dict[str, Any], str], str]] = None
    """Color 產品資訊 - 顏色 -  有規格商品請將請求帶在 variations 欄位中  Requests for products with variants must include them in the variations field.  若為有規格商品且規格類型為顏色，則不允許調整產品資訊 - 顏色  If the type of variant_options is color, feed_variations.color is not allowed to change."""
    size: Optional[Union[Union[Dict[str, Any], str], str]] = None
    """Size 產品資訊 - 尺寸 - 有規格商品請將請求帶在 variations 欄位中  Requests for products with variants must include them in the variations field.  若為有規格商品且規格類型為尺寸，則不允許調整產品資訊 - 尺寸  If the type of variant_options is size, feed_variations.size is not allowed to change."""
    material: Optional[str] = None
    """Material 產品資訊 - 材質 - 有規格商品請將請求帶在 variations 欄位中  Requests for products with variants must include them in the variations field."""

class UpdateProductBody(BaseModel):
    """Payload for updating product"""
    title_translations: "Optional[Translatable]" = None
    summary_translations: "Optional[Translatable]" = None
    description_translations: "Optional[Translatable]" = None
    show_custom_related_products: Optional[bool] = None
    related_product_ids: Optional[List[str]] = None
    same_price: Optional[bool] = None
    location_id: Optional[str] = None
    sku: Optional[str] = None
    seo_title_translations: "Optional[Translatable]" = None
    seo_description_translations: "Optional[Translatable]" = None
    seo_keywords: Optional[str] = None
    link: Optional[str] = None
    is_reminder_active: Optional[bool] = None
    is_preorder: Optional[bool] = None
    preorder_limit: Optional[int] = None
    preorder_note_translations: "Optional[Translatable]" = None
    max_order_quantity: Optional[int] = None
    weight: Optional[float] = None
    tags: Optional[str] = None
    """Tags 標籤  *Tags are used to search products at the admin panel and help set up the product-related coupons.  標籤功能用作商品搜尋，並能為指定商品設置優惠券的用途。"""
    blacklisted_delivery_option_ids: Optional[List[str]] = None
    blacklisted_payment_ids: Optional[List[str]] = None
    available_start_time: Optional[str] = None
    """Available start time, optional, accurate to the minute.  It is recommended to set it to a future time.  When both the start time and end time are left blank, there is no restriction on the product’s sale period.  When only the start time is set, the product cannot be sold before the start time.  It can be sold from the start time onward, with no end time for the sale.  When both the start time and end time are set, and the start time is earlier than the end time, the product can be sold from the start time onward; it cannot be sold once the end time is reached.  If the end time is earlier than or equal to the start time, the setting will become invalid.  The product may not be added to the shopping cart, or checkout may fail.  If only the end time is set, the setting will also become invalid and may prevent customers from completing checkout.  銷售開始時間，選填，精確至分鐘。  建議設定為未來時間。  開始時間與結束時間皆留空時，表示不限制商品的銷售時間。  僅設定開始時間時，商品在開始時間前不可售；自開始時間起可售，且沒有銷售結束時間。  若同時設定開始時間與結束時間，且開始時間早於結束時間時，商品自開始時間起可售；結束時間到達後即不可售。  若結束時間早於或等於開始時間，則屬於無效資料，商品可能無法加入購物車或完成結帳。  若僅設定結束時間，也屬於無效資料，可能導致顧客無法完成結帳。"""
    available_end_time: Optional[str] = None
    """Available end time, optional, accurate to the minute.  It is recommended to set it to a future time.  If available_start_time is also set, the end time must be later than the start time.  銷售結束時間，選填，精確至分鐘。  建議設定為未來時間。  若同時設定銷售開始時間，則結束時間必須晚於開始時間。"""
    schedule_publish_at: Optional[str] = None
    category_ids: Optional[List[str]] = None
    tax_type: Optional[str] = None
    """Tax type 國內稅項"""
    oversea_tax_type: Optional[str] = None
    """Oversea tax type 海外稅項"""
    status: Optional[Union[Literal['active', 'draft', 'removed', 'hidden'], str]] = None
    images: Optional[List[str]] = None
    detail_images: Optional[List[str]] = None
    """Additional Product Photos 更多商品圖片"""
    gtin: Optional[str] = None
    """Barcode 商品條碼編號 - 有規格商品請將請求帶在 variations 欄位中  Requests for products with variants must include them in the variant_options field."""
    barcode_type: Optional[Union[Literal['Code 128', 'Bookland EAN', 'ISBN'], str]] = None
    variant_custom_type_translations: Optional[List[Variant_Custom_Type_TranslationsItem]] = None
    variant_options: Optional[List[Dict[str, Any]]] = None
    is_replace_variations: Optional[bool] = None
    """Is replacing variations? 是否更換全部規格?"""
    variations: "Optional[List[ProductVariation]]" = None
    unlimited_quantity: Optional[bool] = None
    default_show_image_selector: Optional[bool] = None
    """Show variation photos. 展示商品規格圖像。"""
    allow_gift: Optional[bool] = None
    """Specifies whether the item can be set as a gift.  是否可以設為贈品  true: the product can be set as a gift.  false: the product cannot be set as a gift."""
    is_custom: Optional[bool] = None
    """Specifies whether the item can be set as a customized product. 是否可以設為訂制商品  true: the product can be set as a custom product.  false: the product cannot be set as a custom product."""
    brand: Optional[str] = None
    """Product brand 商品品牌 字數不可超過 100 字  Max length is 100 characters."""
    gender: Optional[Union[Literal['unisex', 'male', 'female'], str]] = None
    """Product Category: Gender 產品類別：性別 -  male 男性  female 女性  unisex 男女通用 (default)"""
    age_group: Optional[Union[Literal['all_ages', 'adult', 'teen', 'kids', 'toddler', 'infant', 'newborn'], str]] = None
    """Product Category:Age Group 產品類別：年齡層 -  all_ages 全年齡 (default)  adult 成人  teen 青少年  kids 兒童  toddler 幼兒  infant 嬰兒  newborn 新生兒"""
    adult: Optional[Union[Literal['yes', 'no'], str]] = None
    """Product Category:Adult 產品類別：成人 -  yes: the product is classified as adult content  no: the product is not classified as adult content (default)"""
    condition: Optional[Union[Literal['new', 'refurbished', 'used'], str]] = None
    """Product Category:Condition 產品類別：狀況 -  new 新品 (default)  refurbished 整新品  used 二手"""
    mpn: Optional[str] = None
    """Manufacturer Part Number 製造編號 - 有規格商品請將請求帶在 variations 欄位中  Requests for products with variants must include them in the variant_options field."""
    feed_variations: Optional[Union[Feed_VariationsConfig, List[Feed_VariationsConfig]]] = None
    """Feed Variations 產品資訊 - 顏色、尺寸、材質"""
    cart_tag_id: Optional[str] = None
    """Product Attribute 商品屬性設置"""