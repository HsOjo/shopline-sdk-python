"""Shopline API 数据模型"""

from .addon_product import AddonProduct
from .affiliate_campaign import AffiliateCampaign
from .affiliate_campaign_order import AffiliateCampaignOrder
from .affiliate_campaign_orders import AffiliateCampaignOrders
from .affiliate_campaigns import AffiliateCampaigns
from .agent import Agent
from .app_metafield_value import AppMetafieldValue
from .app_setting import AppSetting
from .bad_request_error import BadRequestError
from .blog_categories import BlogCategories
from .blog_category import BlogCategory
from .blog_post import BlogPost
from .blog_posts import BlogPosts
from .bulk_delete_metafield_body import BulkDeleteMetafieldBody
from .bulk_media_result import BulkMediaResult
from .bulk_update_app_metafield_body import BulkUpdateAppMetafieldBody
from .bulk_update_metafield_body import BulkUpdateMetafieldBody
from .campaign_product import CampaignProduct
from .cart import Cart
from .cart_delivery import CartDelivery
from .cart_item import CartItem
from .cart_product import CartProduct
from .cart_product_variation import CartProductVariation
from .cart_promotion import CartPromotion
from .category import Category
from .channel import Channel
from .channels import Channels
from .checkout_setting import CheckoutSetting
from .coupon_item import CouponItem
from .create_app_metafield_body import CreateAppMetafieldBody
from .create_category_body import CreateCategoryBody
from .create_channel_price_body import CreateChannelPriceBody
from .create_customer_body import CreateCustomerBody
from .create_event_tracker_body import CreateEventTrackerBody
from .create_flash_price_campaign_body import CreateFlashPriceCampaignBody
from .create_metafield_body import CreateMetafieldBody
from .create_metafield_definition_body import CreateMetafieldDefinitionBody
from .create_page_body import CreatePageBody
from .create_product_body import CreateProductBody
from .create_product_review_comment_body import CreateProductReviewCommentBody
from .create_product_variation_body import CreateProductVariationBody
from .create_promotion_body import CreatePromotionBody
from .create_return_order_body import CreateReturnOrderBody
from .create_sub_res_app_metafield_body import CreateSubResAppMetafieldBody
from .create_sub_res_metafield_body import CreateSubResMetafieldBody
from .create_user_coupon_body import CreateUserCouponBody
from .create_webhook_body import CreateWebhookBody
from .create_wish_list_item_body import CreateWishListItemBody
from .cursor_based_paginatable import CursorBasedPaginatable
from .custom_code_error import CustomCodeError
from .custom_field import CustomField
from .customer import Customer
from .customer_coupon_promotions import CustomerCouponPromotions
from .customer_group import CustomerGroup
from .customer_promotion import CustomerPromotion
from .delivery_option import DeliveryOption
from .delivery_time_slot import DeliveryTimeSlot
from .domains_setting import DomainsSetting
from .domains_setting_webmaster import DomainsSettingWebmaster
from .event_tracker import EventTracker
from .event_trackers import EventTrackers
from .extend_promotion import ExtendPromotion
from .filter_tag import FilterTag
from .flash_price_campaign import FlashPriceCampaign
from .flash_price_campaigns import FlashPriceCampaigns
from .forbidden_error import ForbiddenError
from .gift import Gift
from .global_section_settings import GlobalSectionSettings
from .inventory_transfer import InventoryTransfer
from .inventory_transfer_item import InventoryTransferItem
from .inventory_transfers import InventoryTransfers
from .invoice import Invoice
from .job import Job
from .jobs import Jobs
from .layouts_setting import LayoutsSetting
from .limit_exceeded_error import LimitExceededError
from .link import Link
from .media import Media
from .media_processing import MediaProcessing
from .media_upload_error import MediaUploadError
from .member_point import MemberPoint
from .member_point_rule import MemberPointRule
from .member_point_rules import MemberPointRules
from .member_points import MemberPoints
from .membership_info import MembershipInfo
from .membership_tier import MembershipTier
from .membership_tier_action_log import MembershipTierActionLog
from .membership_tier_action_logs import MembershipTierActionLogs
from .membership_tier_rule import MembershipTierRule
from .merchant import Merchant
from .merchant_tax import MerchantTax
from .metafield_definition import MetafieldDefinition
from .metafield_value import MetafieldValue
from .money import Money
from .multipass_linking import MultipassLinking
from .multipass_linkings import MultipassLinkings
from .multipass_secret import MultipassSecret
from .not_found_error import NotFoundError
from .order import Order
from .order_action_log import OrderActionLog
from .order_action_logs import OrderActionLogs
from .order_agent import OrderAgent
from .order_campaign_item import OrderCampaignItem
from .order_comment import OrderComment
from .order_conversation import OrderConversation
from .order_conversations import OrderConversations
from .order_conversations_message import OrderConversationsMessage
from .order_conversations_messages import OrderConversationsMessages
from .order_customer_info import OrderCustomerInfo
from .order_delivery import OrderDelivery
from .order_delivery_address import OrderDeliveryAddress
from .order_delivery_data import OrderDeliveryData
from .order_inspect_item import OrderInspectItem
from .order_invoice import OrderInvoice
from .order_item import OrderItem
from .order_payment import OrderPayment
from .order_promotion_item import OrderPromotionItem
from .order_source import OrderSource
from .order_transaction import OrderTransaction
from .orders_setting import OrdersSetting
from .page import Page
from .page_block_settings import PageBlockSettings
from .page_section import PageSection
from .page_section_schema import PageSectionSchema
from .page_section_settings import PageSectionSettings
from .page_sections import PageSections
from .paginatable import Paginatable
from .payment import Payment
from .payment_config_data import PaymentConfigData
from .payments_setting import PaymentsSetting
from .pos_agent import PosAgent
from .pos_channel import PosChannel
from .pos_payment import PosPayment
from .pos_setting import PosSetting
from .pos_staff import PosStaff
from .pos_warehouse import PosWarehouse
from .price_detail import PriceDetail
from .price_set import PriceSet
from .price_sets import PriceSets
from .product import Product
from .product_price_tier import ProductPriceTier
from .product_related_theme_settings import ProductRelatedThemeSettings
from .product_review_comment import ProductReviewComment
from .product_review_comments import ProductReviewComments
from .product_review_setting import ProductReviewSetting
from .product_stock import ProductStock
from .product_subscription import ProductSubscription
from .product_subscription_update import ProductSubscriptionUpdate
from .product_subscription_update_error_response import ProductSubscriptionUpdateErrorResponse
from .product_subscription_update_response import ProductSubscriptionUpdateResponse
from .product_variation import ProductVariation
from .products_setting import ProductsSetting
from .promotion import Promotion
from .promotion_condition import PromotionCondition
from .promotions_setting import PromotionsSetting
from .public_api_error import PublicApiError
from .purchase_order import PurchaseOrder
from .purchase_order_item import PurchaseOrderItem
from .purchase_orders import PurchaseOrders
from .request_invoice_creation_error_response import RequestInvoiceCreationErrorResponse
from .request_invoice_creation_response import RequestInvoiceCreationResponse
from .return_order import ReturnOrder
from .return_order_delivery import ReturnOrderDelivery
from .return_order_delivery_address import ReturnOrderDeliveryAddress
from .return_order_delivery_data import ReturnOrderDeliveryData
from .return_order_item import ReturnOrderItem
from .return_order_payment import ReturnOrderPayment
from .return_order_promotion_item import ReturnOrderPromotionItem
from .return_order_ref_data import ReturnOrderRefData
from .return_orders import ReturnOrders
from .sale_comment import SaleComment
from .sale_customer import SaleCustomer
from .sale_product import SaleProduct
from .save_draft_body import SaveDraftBody
from .search_products_body import SearchProductsBody
from .selling_plan import SellingPlan
from .selling_plan_delivery_policy import SellingPlanDeliveryPolicy
from .selling_plan_group import SellingPlanGroup
from .selling_plan_group_resource import SellingPlanGroupResource
from .selling_plan_groups import SellingPlanGroups
from .selling_plan_groups_cursor_based import SellingPlanGroupsCursorBased
from .server_error import ServerError
from .settings import Settings
from .shop_conversation import ShopConversation
from .shop_conversations import ShopConversations
from .shop_conversations_message import ShopConversationsMessage
from .shop_conversations_messages import ShopConversationsMessages
from .shop_setting import ShopSetting
from .staff import Staff
from .staged_upload_result import StagedUploadResult
from .staged_upload_target import StagedUploadTarget
from .stock import Stock
from .store_credit import StoreCredit
from .storefront_o_auth_application import StorefrontOAuthApplication
from .storefront_o_auth_applications import StorefrontOAuthApplications
from .storefront_token import StorefrontToken
from .storefront_token_merchant import StorefrontTokenMerchant
from .supplier import Supplier
from .taggable import Taggable
from .tax import Tax
from .tax_info import TaxInfo
from .tax_region import TaxRegion
from .tax_setting import TaxSetting
from .theme import Theme
from .theme_schema import ThemeSchema
from .theme_setting import ThemeSetting
from .third_party_ads_setting import ThirdPartyAdsSetting
from .translatable import Translatable
from .translatable_array import TranslatableArray
from .unauthorized_error import UnauthorizedError
from .unprocessable_entity_error import UnprocessableEntityError
from .update_addon_product_body import UpdateAddonProductBody
from .update_app_metafield_body import UpdateAppMetafieldBody
from .update_category_body import UpdateCategoryBody
from .update_channel_price_body import UpdateChannelPriceBody
from .update_customer_body import UpdateCustomerBody
from .update_event_tracker_body import UpdateEventTrackerBody
from .update_gift_body import UpdateGiftBody
from .update_metafield_body import UpdateMetafieldBody
from .update_product_body import UpdateProductBody
from .update_product_review_comment_body import UpdateProductReviewCommentBody
from .update_product_variation_body import UpdateProductVariationBody
from .update_promotion_body import UpdatePromotionBody
from .update_return_order_body import UpdateReturnOrderBody
from .update_webhook_body import UpdateWebhookBody
from .user_coupon import UserCoupon
from .user_coupon_rule import UserCouponRule
from .user_coupons import UserCoupons
from .user_credit_rule import UserCreditRule
from .users_setting import UsersSetting
from .utm_data import UtmData
from .warehouse import Warehouse
from .webhook import Webhook
from .webhooks import Webhooks
from .wish_list_item import WishListItem
from .wish_list_items import WishListItems
from .retail_status import retail_status
from .status import status

# 导出所有模型
__all__ = [
    "AddonProduct",
    "AffiliateCampaign",
    "AffiliateCampaignOrder",
    "AffiliateCampaignOrders",
    "AffiliateCampaigns",
    "Agent",
    "AppMetafieldValue",
    "AppSetting",
    "BadRequestError",
    "BlogCategories",
    "BlogCategory",
    "BlogPost",
    "BlogPosts",
    "BulkDeleteMetafieldBody",
    "BulkMediaResult",
    "BulkUpdateAppMetafieldBody",
    "BulkUpdateMetafieldBody",
    "CampaignProduct",
    "Cart",
    "CartDelivery",
    "CartItem",
    "CartProduct",
    "CartProductVariation",
    "CartPromotion",
    "Category",
    "Channel",
    "Channels",
    "CheckoutSetting",
    "CouponItem",
    "CreateAppMetafieldBody",
    "CreateCategoryBody",
    "CreateChannelPriceBody",
    "CreateCustomerBody",
    "CreateEventTrackerBody",
    "CreateFlashPriceCampaignBody",
    "CreateMetafieldBody",
    "CreateMetafieldDefinitionBody",
    "CreatePageBody",
    "CreateProductBody",
    "CreateProductReviewCommentBody",
    "CreateProductVariationBody",
    "CreatePromotionBody",
    "CreateReturnOrderBody",
    "CreateSubResAppMetafieldBody",
    "CreateSubResMetafieldBody",
    "CreateUserCouponBody",
    "CreateWebhookBody",
    "CreateWishListItemBody",
    "CursorBasedPaginatable",
    "CustomCodeError",
    "CustomField",
    "Customer",
    "CustomerCouponPromotions",
    "CustomerGroup",
    "CustomerPromotion",
    "DeliveryOption",
    "DeliveryTimeSlot",
    "DomainsSetting",
    "DomainsSettingWebmaster",
    "EventTracker",
    "EventTrackers",
    "ExtendPromotion",
    "FilterTag",
    "FlashPriceCampaign",
    "FlashPriceCampaigns",
    "ForbiddenError",
    "Gift",
    "GlobalSectionSettings",
    "InventoryTransfer",
    "InventoryTransferItem",
    "InventoryTransfers",
    "Invoice",
    "Job",
    "Jobs",
    "LayoutsSetting",
    "LimitExceededError",
    "Link",
    "Media",
    "MediaProcessing",
    "MediaUploadError",
    "MemberPoint",
    "MemberPointRule",
    "MemberPointRules",
    "MemberPoints",
    "MembershipInfo",
    "MembershipTier",
    "MembershipTierActionLog",
    "MembershipTierActionLogs",
    "MembershipTierRule",
    "Merchant",
    "MerchantTax",
    "MetafieldDefinition",
    "MetafieldValue",
    "Money",
    "MultipassLinking",
    "MultipassLinkings",
    "MultipassSecret",
    "NotFoundError",
    "Order",
    "OrderActionLog",
    "OrderActionLogs",
    "OrderAgent",
    "OrderCampaignItem",
    "OrderComment",
    "OrderConversation",
    "OrderConversations",
    "OrderConversationsMessage",
    "OrderConversationsMessages",
    "OrderCustomerInfo",
    "OrderDelivery",
    "OrderDeliveryAddress",
    "OrderDeliveryData",
    "OrderInspectItem",
    "OrderInvoice",
    "OrderItem",
    "OrderPayment",
    "OrderPromotionItem",
    "OrderSource",
    "OrderTransaction",
    "OrdersSetting",
    "Page",
    "PageBlockSettings",
    "PageSection",
    "PageSectionSchema",
    "PageSectionSettings",
    "PageSections",
    "Paginatable",
    "Payment",
    "PaymentConfigData",
    "PaymentsSetting",
    "PosAgent",
    "PosChannel",
    "PosPayment",
    "PosSetting",
    "PosStaff",
    "PosWarehouse",
    "PriceDetail",
    "PriceSet",
    "PriceSets",
    "Product",
    "ProductPriceTier",
    "ProductRelatedThemeSettings",
    "ProductReviewComment",
    "ProductReviewComments",
    "ProductReviewSetting",
    "ProductStock",
    "ProductSubscription",
    "ProductSubscriptionUpdate",
    "ProductSubscriptionUpdateErrorResponse",
    "ProductSubscriptionUpdateResponse",
    "ProductVariation",
    "ProductsSetting",
    "Promotion",
    "PromotionCondition",
    "PromotionsSetting",
    "PublicApiError",
    "PurchaseOrder",
    "PurchaseOrderItem",
    "PurchaseOrders",
    "RequestInvoiceCreationErrorResponse",
    "RequestInvoiceCreationResponse",
    "ReturnOrder",
    "ReturnOrderDelivery",
    "ReturnOrderDeliveryAddress",
    "ReturnOrderDeliveryData",
    "ReturnOrderItem",
    "ReturnOrderPayment",
    "ReturnOrderPromotionItem",
    "ReturnOrderRefData",
    "ReturnOrders",
    "SaleComment",
    "SaleCustomer",
    "SaleProduct",
    "SaveDraftBody",
    "SearchProductsBody",
    "SellingPlan",
    "SellingPlanDeliveryPolicy",
    "SellingPlanGroup",
    "SellingPlanGroupResource",
    "SellingPlanGroups",
    "SellingPlanGroupsCursorBased",
    "ServerError",
    "Settings",
    "ShopConversation",
    "ShopConversations",
    "ShopConversationsMessage",
    "ShopConversationsMessages",
    "ShopSetting",
    "Staff",
    "StagedUploadResult",
    "StagedUploadTarget",
    "Stock",
    "StoreCredit",
    "StorefrontOAuthApplication",
    "StorefrontOAuthApplications",
    "StorefrontToken",
    "StorefrontTokenMerchant",
    "Supplier",
    "Taggable",
    "Tax",
    "TaxInfo",
    "TaxRegion",
    "TaxSetting",
    "Theme",
    "ThemeSchema",
    "ThemeSetting",
    "ThirdPartyAdsSetting",
    "Translatable",
    "TranslatableArray",
    "UnauthorizedError",
    "UnprocessableEntityError",
    "UpdateAddonProductBody",
    "UpdateAppMetafieldBody",
    "UpdateCategoryBody",
    "UpdateChannelPriceBody",
    "UpdateCustomerBody",
    "UpdateEventTrackerBody",
    "UpdateGiftBody",
    "UpdateMetafieldBody",
    "UpdateProductBody",
    "UpdateProductReviewCommentBody",
    "UpdateProductVariationBody",
    "UpdatePromotionBody",
    "UpdateReturnOrderBody",
    "UpdateWebhookBody",
    "UserCoupon",
    "UserCouponRule",
    "UserCoupons",
    "UserCreditRule",
    "UsersSetting",
    "UtmData",
    "Warehouse",
    "Webhook",
    "Webhooks",
    "WishListItem",
    "WishListItems",
    "retail_status",
    "status",
]

_MODEL_REGISTRY = {
    n: globals()[n] for n in __all__
    if isinstance(globals().get(n), type)
}
for _ in range(2):
    for _cls in _MODEL_REGISTRY.values():
        try:
            _cls.model_rebuild(_types_namespace=_MODEL_REGISTRY)
        except Exception:  # 个别模型引用暂不可解析时保持惰性，使用时再报
            pass