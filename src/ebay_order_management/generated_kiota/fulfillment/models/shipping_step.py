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
    from .extended_contact import ExtendedContact

@dataclass
class ShippingStep(AdditionalDataHolder, Parsable):
    """
    This type contains shipping information for a fulfillment, including the shipping carrier, the shipping service option, the shipment destination, and the international shipping provider reference ID.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container consists of shipping and contact information about the individual or organization to whom the fulfillment package will be shipped.<br><span class="tablenote"><strong>Note:</strong> When <strong>FulfillmentInstructionsType</strong> is <code>FULFILLED_BY_EBAY</code>, there will be no <strong>shipTo</strong> address displayed.</span><br><span class="tablenote"><strong>Note:</strong> For digital items, this address is the same as the Buyer's Registration Address.</span><br><span class="tablenote"><strong>Note:</strong> For an eBay International Shipping shipment, this is the address of the international shipping provider's domestic warehouse. The international shipping provider is responsible for delivery to the final destination address.</span>
    ship_to: Optional[ExtendedContact] = None
    # This is the unique identifier that may be needed for the shipping label if the order is going through an eBay-intermediated international shipping program. This field is generally returned if the <strong>fulfillmentStartInstructions.ebaySupportedFulfillment</strong> field is returned as <code>true</code>. The international shipping provider uses the <strong>shipToReferenceId</strong> value as the primary reference number to retrieve the relevant details about the buyer, the order, and the fulfillment, so the shipment can be completed. <br><br>Sellers must include this value on the shipping label immediately above the street address of the international shipping provider.
    ship_to_reference_id: Optional[str] = None
    # The unique identifier of the shipping carrier being used to ship the line item. <br><br><span class="tablenote"><strong>Note:</strong> The Metadata API's <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingcarriers " target="_blank">getShippingCarriers</a> method can be used to retrieve the latest shipping carrier codes for a marketplace/country.</span>
    shipping_carrier_code: Optional[str] = None
    # The unique identifier of the shipping service option being used to ship the line item.<br><br><span class="tablenote"><strong>Note:</strong> Use the Metadata API's <a href="/develop/api/sell/metadata_api#sell-metadata_api-shipping:marketplace-getshippingservices" target="_blank">getShippingServices</a> method to retrieve the latest shipping service codes for a marketplace/country.</span>
    shipping_service_code: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingStep:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingStep
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingStep()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .extended_contact import ExtendedContact

        from .extended_contact import ExtendedContact

        fields: dict[str, Callable[[Any], None]] = {
            "shipTo": lambda n : setattr(self, 'ship_to', n.get_object_value(ExtendedContact)),
            "shipToReferenceId": lambda n : setattr(self, 'ship_to_reference_id', n.get_str_value()),
            "shippingCarrierCode": lambda n : setattr(self, 'shipping_carrier_code', n.get_str_value()),
            "shippingServiceCode": lambda n : setattr(self, 'shipping_service_code', n.get_str_value()),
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
        writer.write_object_value("shipTo", self.ship_to)
        writer.write_str_value("shipToReferenceId", self.ship_to_reference_id)
        writer.write_str_value("shippingCarrierCode", self.shipping_carrier_code)
        writer.write_str_value("shippingServiceCode", self.shipping_service_code)
        writer.write_additional_data_value(self.additional_data)
    

