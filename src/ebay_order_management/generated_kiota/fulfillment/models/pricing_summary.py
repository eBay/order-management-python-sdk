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

@dataclass
class PricingSummary(AdditionalDataHolder, Parsable):
    """
    This type contains a summary of cumulative costs and charges for all line items of an order, including item price, price adjustments, sales taxes, delivery costs, and order discounts.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container shows the total amount of any adjustments that were applied to the cost of the item(s) in the order. This amount does not include shipping, discounts, fixed fees, or taxes.<br><br>This container is only returned if price adjustments were made to the order after the initial transaction/commitment to buy occurred.
    adjustment: Optional[Amount] = None
    # This container shows the total cost of delivering the order to the buyer before any shipping/delivery discount is applied.
    delivery_cost: Optional[Amount] = None
    # This container shows the total amount of delivery discounts (including shipping discounts) that apply to the order. This should be a negative real number.<br><br>This container is only returned if delivery discounts are being applied to the order.
    delivery_discount: Optional[Amount] = None
    # This container shows the total amount of any special fees applied to the order, such as a tire recycling fee or an electronic waste fee. <br><br>This container is returned if special fees are being applied to the order and if the <strong>fieldGroups</strong> is set to <code>TAX_BREAKDOWN</code>.
    fee: Optional[Amount] = None
    # This container shows the total amount of all item price discounts (including promotions) that apply to the order and reduce its cost to the buyer. This should be a negative real number. <br><br>This container is only returned if special discounts are being applied to the order.
    price_discount: Optional[Amount] = None
    # This container shows the cumulative costs of of all units of all line items in the order before any discount is applied.
    price_subtotal: Optional[Amount] = None
    # This container shows the total amount of tax for the order. To calculate the tax percentage rate, divide this value by the value of the <strong>total</strong> field. <br><br>This container is only returned if any type of tax (sales tax, tax on shipping, tax on handling, import tax, etc.) is applied to the order.
    tax: Optional[Amount] = None
    # The total cost of the order after adding all line item costs, delivery costs, sales tax, and special fees and then subtracting all special discounts and price adjustments.<br><br><span class="tablenote"><strong>Note:</strong> For orders that are subject to eBay 'Collect and Remit' tax, the 'Collect and Remit' tax amount for the order will be included in this <strong>total</strong> value only when the <strong>fieldGroups</strong> query parameter is set to <code>TAX_BREAKDOWN</code>. If the <strong>fieldGroups</strong> query parameter is not set to <code>TAX_BREAKDOWN</code>, 'Collect and Remit' will not be added into this <strong>total</strong> value.<br><br>To determine if 'Collect and Remit' taxes were added into this <strong>total</strong> value, the user can check for the corresponding <strong>lineItems.ebayCollectAndRemitTaxes</strong> and the <strong>lineItems.taxes</strong> containers in the response. If both of these containers appear for one or more line items in the response with the following <strong>taxType</strong> values, the 'Collect and Remit' tax amount that the buyer paid is included in this amount:<ul><li><code>STATE_SALES_TAX</code>: US state-mandated sales tax</li><li><code>PROVINCE_SALES_TAX</code>: Provincial Sales Tax in Canada</li><li><code>GST</code>: 'Good and Services' tax in Canada, Australia, and New Zealand</li><li><code>VAT</code>: VAT collected for UK and EU countries</li></ul></span>
    total: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PricingSummary:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PricingSummary
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PricingSummary()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "adjustment": lambda n : setattr(self, 'adjustment', n.get_object_value(Amount)),
            "deliveryCost": lambda n : setattr(self, 'delivery_cost', n.get_object_value(Amount)),
            "deliveryDiscount": lambda n : setattr(self, 'delivery_discount', n.get_object_value(Amount)),
            "fee": lambda n : setattr(self, 'fee', n.get_object_value(Amount)),
            "priceDiscount": lambda n : setattr(self, 'price_discount', n.get_object_value(Amount)),
            "priceSubtotal": lambda n : setattr(self, 'price_subtotal', n.get_object_value(Amount)),
            "tax": lambda n : setattr(self, 'tax', n.get_object_value(Amount)),
            "total": lambda n : setattr(self, 'total', n.get_object_value(Amount)),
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
        writer.write_object_value("adjustment", self.adjustment)
        writer.write_object_value("deliveryCost", self.delivery_cost)
        writer.write_object_value("deliveryDiscount", self.delivery_discount)
        writer.write_object_value("fee", self.fee)
        writer.write_object_value("priceDiscount", self.price_discount)
        writer.write_object_value("priceSubtotal", self.price_subtotal)
        writer.write_object_value("tax", self.tax)
        writer.write_object_value("total", self.total)
        writer.write_additional_data_value(self.additional_data)
    

