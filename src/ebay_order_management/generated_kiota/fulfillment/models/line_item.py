# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .amount import Amount
    from .applied_promotion import AppliedPromotion
    from .combine_shipping import CombineShipping
    from .delivery_cost import DeliveryCost
    from .ebay_collected_charges import EbayCollectedCharges
    from .ebay_collect_and_remit_tax import EbayCollectAndRemitTax
    from .ebay_live_context import EbayLiveContext
    from .gift_details import GiftDetails
    from .item_location import ItemLocation
    from .line_item_fulfillment_instructions import LineItemFulfillmentInstructions
    from .line_item_fulfillment_status_enum import LineItemFulfillmentStatusEnum
    from .line_item_properties import LineItemProperties
    from .line_item_refund import LineItemRefund
    from .linked_order_line_item import LinkedOrderLineItem
    from .marketplace_id_enum import MarketplaceIdEnum
    from .name_value_pair import NameValuePair
    from .property_ import Property_
    from .purchase_source_enum import PurchaseSourceEnum
    from .sold_format_enum import SoldFormatEnum
    from .tax import Tax

@dataclass
class LineItem(AdditionalDataHolder, Parsable):
    """
    This type contains the details of each line item in an order.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array contains information about one or more discounts applied to the line item. It is always returned, but will be returned as an empty array if no special discounts apply to the order line item.
    applied_promotions: Optional[list[AppliedPromotion]] = None
    # This container is returned only if the line item is associated with a combine-shipping group. It contains details about the combine-shipping window for the line item.
    combine_shipping: Optional[CombineShipping] = None
    # This array is only returned for a Parts & Accessory item and identifies the buyer's motor vehicle that is compatible with the part or accessory.
    compatibility_properties: Optional[list[Property_]] = None
    # This container consists of a breakdown of all costs associated with the fulfillment of the line item.
    delivery_cost: Optional[DeliveryCost] = None
    # The cost of the line item after applying any discounts. This container is only returned if the order line item was discounted.
    discounted_line_item_cost: Optional[Amount] = None
    # This container will be returned if the order line item is subject to a 'Collect and Remit' tax that eBay will collect and remit to the proper taxing authority on the buyer's behalf.<br><br>'Collect and Remit' tax includes:<ul><li>US state-mandated sales tax</li><li>Federal and Provincial Sales Tax in Canada</li><li>'Goods and Services' tax in Canada, Australia, New Zealand, and Jersey</li><li>VAT collected for the UK, EU countries, Kazakhstan, and Belarus</li><li>Sales & Service Tax (SST) in Malaysia</li></ul>The amount of this tax is shown in the <strong>amount</strong> field, and the type of tax is shown in the <strong>taxType</strong> field.<br><br>EBay will display the tax type and amount during checkout in accordance with the buyer's address, and handle collection and remittance of the tax without requiring the seller to take any action.
    ebay_collect_and_remit_taxes: Optional[list[EbayCollectAndRemitTax]] = None
    # This container consists of a breakdown of costs that are collected by eBay from the buyer for this order. <br><br><span class="tablenote"><strong>Note:</strong> Currently, this container is returned only if eBay is directly charging the buyer for eBay shipping.</span>
    ebay_collected_charges: Optional[EbayCollectedCharges] = None
    # This container is returned only if the line item was purchased through an eBay Live event. It contains details about the associated eBay Live event.
    ebay_live_context: Optional[EbayLiveContext] = None
    # This container consists of information that is needed by the seller to send a digital gift card to the buyer or recipient of the digital gift card. This container is only returned and applicable for digital gift card line items.
    gift_details: Optional[GiftDetails] = None
    # This container field describes the physical location of the order line item.<br><br><span class="tablenote"><strong>Note:</strong> If the item is shipped from a fulfillment center location through the Multi&#8209;Warehouse Program, this container will return the location details of the fulfillment center closest to the buyer.</span>
    item_location: Optional[ItemLocation] = None
    # The eBay-generated legacy listing item ID of the listing. Note that the unique identifier of a listing in REST-based APIs is called the <strong>listingId</strong> instead.
    legacy_item_id: Optional[str] = None
    # The unique identifier of a single variation within a multiple-variation listing. This field is only returned if the line item purchased was from a multiple-variation listing.
    legacy_variation_id: Optional[str] = None
    # The selling price of the line item before applying any discounts. The value of this field is calculated by multiplying the single unit price by the number of units purchased (value of the <strong>quantity</strong> field).
    line_item_cost: Optional[Amount] = None
    # This container consists of information related to shipping dates and expectations, including the 'ship-by date' and expected delivery windows that are based on the seller's stated handling time and the shipping service option that will be used. These fields provide guidance on making sure expected delivery dates are made.
    line_item_fulfillment_instructions: Optional[LineItemFulfillmentInstructions] = None
    # This enumeration value indicates the current fulfillment status of the line item.
    line_item_fulfillment_status: Optional[LineItemFulfillmentStatusEnum] = None
    # This is the unique identifier of an eBay order line item.
    line_item_id: Optional[str] = None
    # An array of one or more line items related to the corresponding order, but not a part of that order. Details include the order ID, line item ID and title of the linked line item, the seller of that item, item specifics, estimated delivery times, and shipment tracking (if available).
    linked_order_line_items: Optional[list[LinkedOrderLineItem]] = None
    # The unique identifier of the eBay marketplace where the line item was listed.
    listing_marketplace_id: Optional[MarketplaceIdEnum] = None
    # This container is returned to indicate one or more of the following three things: the line item is eligible for buyer protection, the line item resulted from an accepted Best Offer, and/or the line item was purchased via a clickable ad link.
    properties: Optional[LineItemProperties] = None
    # The unique identifier of the eBay marketplace where the line item was listed. Often, the <strong>listingMarketplaceId</strong> and the <strong>purchaseMarketplaceId</strong> identifier are the same, but there are occasions when an item will surface on multiple eBay marketplaces.
    purchase_marketplace_id: Optional[MarketplaceIdEnum] = None
    # This enumeration value indicates the channel through which the line item was purchased.
    purchase_source: Optional[PurchaseSourceEnum] = None
    # The number of units of the line item in the order. These are represented as a group by a single <strong>lineItemId</strong>.
    quantity: Optional[int] = None
    # This array is always returned, but it is returned as an empty array unless the seller has submitted a partial or full refund to the buyer for the order. If a refund has occurred, the refund amount and refund date will be shown for each refund.
    refunds: Optional[list[LineItemRefund]] = None
    # The seller-defined Stock-Keeping Unit (SKU). SKUs are required for all multiple-SKU listings, but are optional for single-SKU listings created through the <strong>GQL Listing API</strong> or <strong>Trading API</strong>. The <strong>Inventory API</strong> requires SKUs for single and multiple-SKU listings.
    sku: Optional[str] = None
    # The listing type used to sell the line item. The most common listing types are <code>AUCTION</code> and <code>FIXED_PRICE</code>.
    sold_format: Optional[SoldFormatEnum] = None
    # This array contains a list of taxes applied to the line item, if any. This array is always returned, but will be returned as empty if no taxes are applicable to the line item.
    taxes: Optional[list[Tax]] = None
    # The title of the listing that the line item belongs to.<br><br><span class="tablenote"><strong>Note:</strong> The Item ID value for the listing will be returned in this field instead of the actual title if this particular listing is on-hold due to an eBay policy violation.</span>
    title: Optional[str] = None
    # This is the total price that the buyer must pay for the line item after all costs (item cost, delivery cost, taxes) are added, minus any discounts and/or promotions.<br><br><span class="tablenote"><strong>Note:</strong> For orders that are subject to eBay 'Collect and Remit' tax, the 'Collect and Remit' tax amount for the order will be included in this <strong>total</strong> value only when the <strong>fieldGroups</strong> query parameter is set to <code>TAX_BREAKDOWN</code>. If the <strong>fieldGroups</strong> query parameter is not set to <code>TAX_BREAKDOWN</code>, 'Collect and Remit' will not be added into this <strong>total</strong> value.<br><br>To determine if 'Collect and Remit' taxes were added into this <strong>total</strong> value, the user can check for the corresponding <strong>lineItems.ebayCollectAndRemitTaxes</strong> and the <strong>lineItems.taxes</strong> containers in the response. If both of these containers appear for one or more line items in the response with the following <strong>taxType</strong> values, the 'Collect and Remit' tax amount that the buyer paid is in this amount:<ul><li><code>STATE_SALES_TAX</code>: US state-mandated sales tax</li><li><code>PROVINCE_SALES_TAX</code>: Provincial Sales Tax in Canada</li><li><code>GST</code>: 'Goods and Services' tax in Canada, Australia, and New Zealand</li><li><code>VAT</code>: VAT collected for UK and EU countries</li></ul></span>
    total: Optional[Amount] = None
    # An array of aspect name-value pairs that identifies the specific variation of a multiple-variation listing. This array can contain multiple name-value pairs, such as <code>color:blue</code> and <code>size:large</code>, and will only be returned for orders created from a multiple-variation listing.
    variation_aspects: Optional[list[NameValuePair]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LineItem:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LineItem
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LineItem()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .applied_promotion import AppliedPromotion
        from .combine_shipping import CombineShipping
        from .delivery_cost import DeliveryCost
        from .ebay_collected_charges import EbayCollectedCharges
        from .ebay_collect_and_remit_tax import EbayCollectAndRemitTax
        from .ebay_live_context import EbayLiveContext
        from .gift_details import GiftDetails
        from .item_location import ItemLocation
        from .line_item_fulfillment_instructions import LineItemFulfillmentInstructions
        from .line_item_fulfillment_status_enum import LineItemFulfillmentStatusEnum
        from .line_item_properties import LineItemProperties
        from .line_item_refund import LineItemRefund
        from .linked_order_line_item import LinkedOrderLineItem
        from .marketplace_id_enum import MarketplaceIdEnum
        from .name_value_pair import NameValuePair
        from .property_ import Property_
        from .purchase_source_enum import PurchaseSourceEnum
        from .sold_format_enum import SoldFormatEnum
        from .tax import Tax

        from .amount import Amount
        from .applied_promotion import AppliedPromotion
        from .combine_shipping import CombineShipping
        from .delivery_cost import DeliveryCost
        from .ebay_collected_charges import EbayCollectedCharges
        from .ebay_collect_and_remit_tax import EbayCollectAndRemitTax
        from .ebay_live_context import EbayLiveContext
        from .gift_details import GiftDetails
        from .item_location import ItemLocation
        from .line_item_fulfillment_instructions import LineItemFulfillmentInstructions
        from .line_item_fulfillment_status_enum import LineItemFulfillmentStatusEnum
        from .line_item_properties import LineItemProperties
        from .line_item_refund import LineItemRefund
        from .linked_order_line_item import LinkedOrderLineItem
        from .marketplace_id_enum import MarketplaceIdEnum
        from .name_value_pair import NameValuePair
        from .property_ import Property_
        from .purchase_source_enum import PurchaseSourceEnum
        from .sold_format_enum import SoldFormatEnum
        from .tax import Tax

        fields: dict[str, Callable[[Any], None]] = {
            "appliedPromotions": lambda n : setattr(self, 'applied_promotions', n.get_collection_of_object_values(AppliedPromotion)),
            "combineShipping": lambda n : setattr(self, 'combine_shipping', n.get_object_value(CombineShipping)),
            "compatibilityProperties": lambda n : setattr(self, 'compatibility_properties', n.get_collection_of_object_values(Property_)),
            "deliveryCost": lambda n : setattr(self, 'delivery_cost', n.get_object_value(DeliveryCost)),
            "discountedLineItemCost": lambda n : setattr(self, 'discounted_line_item_cost', n.get_object_value(Amount)),
            "ebayCollectAndRemitTaxes": lambda n : setattr(self, 'ebay_collect_and_remit_taxes', n.get_collection_of_object_values(EbayCollectAndRemitTax)),
            "ebayCollectedCharges": lambda n : setattr(self, 'ebay_collected_charges', n.get_object_value(EbayCollectedCharges)),
            "ebayLiveContext": lambda n : setattr(self, 'ebay_live_context', n.get_object_value(EbayLiveContext)),
            "giftDetails": lambda n : setattr(self, 'gift_details', n.get_object_value(GiftDetails)),
            "itemLocation": lambda n : setattr(self, 'item_location', n.get_object_value(ItemLocation)),
            "legacyItemId": lambda n : setattr(self, 'legacy_item_id', n.get_str_value()),
            "legacyVariationId": lambda n : setattr(self, 'legacy_variation_id', n.get_str_value()),
            "lineItemCost": lambda n : setattr(self, 'line_item_cost', n.get_object_value(Amount)),
            "lineItemFulfillmentInstructions": lambda n : setattr(self, 'line_item_fulfillment_instructions', n.get_object_value(LineItemFulfillmentInstructions)),
            "lineItemFulfillmentStatus": lambda n : setattr(self, 'line_item_fulfillment_status', n.get_enum_value(LineItemFulfillmentStatusEnum)),
            "lineItemId": lambda n : setattr(self, 'line_item_id', n.get_str_value()),
            "linkedOrderLineItems": lambda n : setattr(self, 'linked_order_line_items', n.get_collection_of_object_values(LinkedOrderLineItem)),
            "listingMarketplaceId": lambda n : setattr(self, 'listing_marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "properties": lambda n : setattr(self, 'properties', n.get_object_value(LineItemProperties)),
            "purchaseMarketplaceId": lambda n : setattr(self, 'purchase_marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "purchaseSource": lambda n : setattr(self, 'purchase_source', n.get_enum_value(PurchaseSourceEnum)),
            "quantity": lambda n : setattr(self, 'quantity', n.get_int_value()),
            "refunds": lambda n : setattr(self, 'refunds', n.get_collection_of_object_values(LineItemRefund)),
            "sku": lambda n : setattr(self, 'sku', n.get_str_value()),
            "soldFormat": lambda n : setattr(self, 'sold_format', n.get_enum_value(SoldFormatEnum)),
            "taxes": lambda n : setattr(self, 'taxes', n.get_collection_of_object_values(Tax)),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
            "total": lambda n : setattr(self, 'total', n.get_object_value(Amount)),
            "variationAspects": lambda n : setattr(self, 'variation_aspects', n.get_collection_of_object_values(NameValuePair)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_collection_of_object_values("appliedPromotions", self.applied_promotions)
        writer.write_object_value("combineShipping", self.combine_shipping)
        writer.write_collection_of_object_values("compatibilityProperties", self.compatibility_properties)
        writer.write_object_value("deliveryCost", self.delivery_cost)
        writer.write_object_value("discountedLineItemCost", self.discounted_line_item_cost)
        writer.write_collection_of_object_values("ebayCollectAndRemitTaxes", self.ebay_collect_and_remit_taxes)
        writer.write_object_value("ebayCollectedCharges", self.ebay_collected_charges)
        writer.write_object_value("ebayLiveContext", self.ebay_live_context)
        writer.write_object_value("giftDetails", self.gift_details)
        writer.write_object_value("itemLocation", self.item_location)
        writer.write_str_value("legacyItemId", self.legacy_item_id)
        writer.write_str_value("legacyVariationId", self.legacy_variation_id)
        writer.write_object_value("lineItemCost", self.line_item_cost)
        writer.write_object_value("lineItemFulfillmentInstructions", self.line_item_fulfillment_instructions)
        writer.write_enum_value("lineItemFulfillmentStatus", self.line_item_fulfillment_status)
        writer.write_str_value("lineItemId", self.line_item_id)
        writer.write_collection_of_object_values("linkedOrderLineItems", self.linked_order_line_items)
        writer.write_enum_value("listingMarketplaceId", self.listing_marketplace_id)
        writer.write_object_value("properties", self.properties)
        writer.write_enum_value("purchaseMarketplaceId", self.purchase_marketplace_id)
        writer.write_enum_value("purchaseSource", self.purchase_source)
        writer.write_int_value("quantity", self.quantity)
        writer.write_collection_of_object_values("refunds", self.refunds)
        writer.write_str_value("sku", self.sku)
        writer.write_enum_value("soldFormat", self.sold_format)
        writer.write_collection_of_object_values("taxes", self.taxes)
        writer.write_str_value("title", self.title)
        writer.write_object_value("total", self.total)
        writer.write_collection_of_object_values("variationAspects", self.variation_aspects)
        writer.write_additional_data_value(self.additional_data)
    

