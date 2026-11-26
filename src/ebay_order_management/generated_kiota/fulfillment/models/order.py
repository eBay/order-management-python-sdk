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
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .amount import Amount
    from .buyer import Buyer
    from .cancel_status import CancelStatus
    from .fulfillment_start_instruction import FulfillmentStartInstruction
    from .line_item import LineItem
    from .order_fulfillment_status import OrderFulfillmentStatus
    from .order_payment_status_enum import OrderPaymentStatusEnum
    from .payment_summary import PaymentSummary
    from .pricing_summary import PricingSummary
    from .program import Program

@dataclass
class Order(AdditionalDataHolder, Parsable):
    """
    This type contains the details of an order, including information about the buyer, order history, shipping fulfillments, line items, costs, payments, and order fulfillment status.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container consists of information about the order's buyer. At this time, only the buyer's eBay user ID is returned, but it's possible that more buyer information can be added to this container in the future.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>. </span>
    buyer: Optional[Buyer] = None
    # This field contains any comments that the buyer left for the seller about the order during the checkout process. This field is only returned if a buyer left comments at checkout time. 
    buyer_checkout_notes: Optional[str] = None
    # This container consists of order cancellation information if a cancel request has been made. This container is always returned, and if no cancel request has been made, the <strong>cancelState</strong> field is returned with a value of <code>NONE_REQUESTED</code>, and an empty <strong>cancelRequests</strong> array is also returned.
    cancel_status: Optional[CancelStatus] = None
    # The date and time that the order was created. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    creation_date: Optional[datetime.datetime] = None
    # This field is only returned if <code>true</code> and indicates that eBay will collect tax (US state-mandated sales tax, Federal and Provincial Sales Tax in Canada, 'Goods and Services' tax in Canada, Australia, and New Zealand, and VAT collected for UK and EU countries,) for at least one line item in the order, and remit the tax to the taxing authority of the buyer's residence. If this field is returned, the seller should search for one or more <strong>ebayCollectAndRemitTaxes</strong> containers at the line item level to get more information about the type of tax and the amount.
    ebay_collect_and_remit_tax: Optional[bool] = None
    # This array contains a list of one or more <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-getshippingfulfillment" target="_blank">getShippingFulfillment</a> call URIs that can be used to retrieve shipping fulfillments that have been set up for the order.
    fulfillment_hrefs: Optional[list[str]] = None
    # This container consists of a set of specifications for fulfilling the order, including the type of fulfillment, shipping carrier and service, shipping address, and estimated delivery window. These instructions are derived from the buyer's and seller's eBay account preferences, the listing parameters, and the buyer's checkout selections. The seller can use them as a starting point for packaging, addressing, and shipping the order.<br><br><span class="tablenote"><strong>Note:</strong> Although this container is presented as an array, it currently returns only one set of fulfillment specifications. Additional array members will be supported in future functionality.</span>
    fulfillment_start_instructions: Optional[list[FulfillmentStartInstruction]] = None
    # The date and time that the order was last modified. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    last_modified_date: Optional[datetime.datetime] = None
    # This array contains the details for all line items that comprise the order.
    line_items: Optional[list[LineItem]] = None
    # The degree to which fulfillment of the order is complete. See the <strong>OrderFulfillmentStatus</strong> type definition for more information about each possible fulfillment state.
    order_fulfillment_status: Optional[OrderFulfillmentStatus] = None
    # The unique identifier of the order. This field is always returned.
    order_id: Optional[str] = None
    # The enumeration value returned in this field indicates the current payment status of an order, or in case of a refund request, the current status of the refund. See the <strong>OrderPaymentStatusEnum</strong> type definition for more information about each possible payment/refund state.
    order_payment_status: Optional[OrderPaymentStatusEnum] = None
    # This container consists of detailed payment information for the order, including buyer payment for the order, refund information (if applicable), and seller payment holds (if applicable).
    payment_summary: Optional[PaymentSummary] = None
    # This container consists of a summary of cumulative costs and charges for all line items of an order, including item price, price adjustments, sales taxes, delivery costs, and order discounts.
    pricing_summary: Optional[PricingSummary] = None
    # This container is returned for orders that are eligible for eBay's Authenticity Guarantee service. The seller ships Authenticity Guarantee service items to the authentication partner instead of the buyer. The authenticator address is found in the <code>fulfillmentStartInstructions.shippingStep.shipTo</code> container. If the item is successfully authenticated, the authenticator will ship the item to the buyer.
    program: Optional[Program] = None
    # An eBay-generated identifier that is used to identify and manage orders through the Selling Manager and Selling Manager Pro tools. This order identifier can also be found on the Orders grid page and in the Sales Record pages in Seller Hub. A <strong>salesRecordReference</strong> number is only generated and returned at the order level, and not at the order line item level.<br><br> In cases where the seller does not have a Selling Manager or Selling Manager Pro subscription nor access to Seller Hub, this field may not be returned.
    sales_record_reference: Optional[str] = None
    # The unique eBay user ID of the seller who sold the order.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>. </span>
    seller_id: Optional[str] = None
    # This is the cumulative base amount used to calculate the final value fees for each order. The final value fees are deducted from the seller payout associated with the order. Final value fees are calculated as a percentage of order cost (item cost + shipping cost) and the percentage rate can vary by eBay category. 
    total_fee_basis_amount: Optional[Amount] = None
    # This is the cumulative fees accrued for the order and deducted from the seller payout.
    total_marketplace_fee: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Order:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Order
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Order()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .buyer import Buyer
        from .cancel_status import CancelStatus
        from .fulfillment_start_instruction import FulfillmentStartInstruction
        from .line_item import LineItem
        from .order_fulfillment_status import OrderFulfillmentStatus
        from .order_payment_status_enum import OrderPaymentStatusEnum
        from .payment_summary import PaymentSummary
        from .pricing_summary import PricingSummary
        from .program import Program

        from .amount import Amount
        from .buyer import Buyer
        from .cancel_status import CancelStatus
        from .fulfillment_start_instruction import FulfillmentStartInstruction
        from .line_item import LineItem
        from .order_fulfillment_status import OrderFulfillmentStatus
        from .order_payment_status_enum import OrderPaymentStatusEnum
        from .payment_summary import PaymentSummary
        from .pricing_summary import PricingSummary
        from .program import Program

        fields: dict[str, Callable[[Any], None]] = {
            "buyer": lambda n : setattr(self, 'buyer', n.get_object_value(Buyer)),
            "buyerCheckoutNotes": lambda n : setattr(self, 'buyer_checkout_notes', n.get_str_value()),
            "cancelStatus": lambda n : setattr(self, 'cancel_status', n.get_object_value(CancelStatus)),
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_datetime_value()),
            "ebayCollectAndRemitTax": lambda n : setattr(self, 'ebay_collect_and_remit_tax', n.get_bool_value()),
            "fulfillmentHrefs": lambda n : setattr(self, 'fulfillment_hrefs', n.get_collection_of_primitive_values(str)),
            "fulfillmentStartInstructions": lambda n : setattr(self, 'fulfillment_start_instructions', n.get_collection_of_object_values(FulfillmentStartInstruction)),
            "lastModifiedDate": lambda n : setattr(self, 'last_modified_date', n.get_datetime_value()),
            "lineItems": lambda n : setattr(self, 'line_items', n.get_collection_of_object_values(LineItem)),
            "orderFulfillmentStatus": lambda n : setattr(self, 'order_fulfillment_status', n.get_enum_value(OrderFulfillmentStatus)),
            "orderId": lambda n : setattr(self, 'order_id', n.get_str_value()),
            "orderPaymentStatus": lambda n : setattr(self, 'order_payment_status', n.get_enum_value(OrderPaymentStatusEnum)),
            "paymentSummary": lambda n : setattr(self, 'payment_summary', n.get_object_value(PaymentSummary)),
            "pricingSummary": lambda n : setattr(self, 'pricing_summary', n.get_object_value(PricingSummary)),
            "program": lambda n : setattr(self, 'program', n.get_object_value(Program)),
            "salesRecordReference": lambda n : setattr(self, 'sales_record_reference', n.get_str_value()),
            "sellerId": lambda n : setattr(self, 'seller_id', n.get_str_value()),
            "totalFeeBasisAmount": lambda n : setattr(self, 'total_fee_basis_amount', n.get_object_value(Amount)),
            "totalMarketplaceFee": lambda n : setattr(self, 'total_marketplace_fee', n.get_object_value(Amount)),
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
        writer.write_object_value("buyer", self.buyer)
        writer.write_str_value("buyerCheckoutNotes", self.buyer_checkout_notes)
        writer.write_object_value("cancelStatus", self.cancel_status)
        writer.write_datetime_value("creationDate", self.creation_date)
        writer.write_bool_value("ebayCollectAndRemitTax", self.ebay_collect_and_remit_tax)
        writer.write_collection_of_primitive_values("fulfillmentHrefs", self.fulfillment_hrefs)
        writer.write_collection_of_object_values("fulfillmentStartInstructions", self.fulfillment_start_instructions)
        writer.write_datetime_value("lastModifiedDate", self.last_modified_date)
        writer.write_collection_of_object_values("lineItems", self.line_items)
        writer.write_enum_value("orderFulfillmentStatus", self.order_fulfillment_status)
        writer.write_str_value("orderId", self.order_id)
        writer.write_enum_value("orderPaymentStatus", self.order_payment_status)
        writer.write_object_value("paymentSummary", self.payment_summary)
        writer.write_object_value("pricingSummary", self.pricing_summary)
        writer.write_object_value("program", self.program)
        writer.write_str_value("salesRecordReference", self.sales_record_reference)
        writer.write_str_value("sellerId", self.seller_id)
        writer.write_object_value("totalFeeBasisAmount", self.total_fee_basis_amount)
        writer.write_object_value("totalMarketplaceFee", self.total_marketplace_fee)
        writer.write_additional_data_value(self.additional_data)
    

