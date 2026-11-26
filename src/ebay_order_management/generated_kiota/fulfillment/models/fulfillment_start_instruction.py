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
    from .address import Address
    from .appointment_details import AppointmentDetails
    from .fulfillment_instructions_type import FulfillmentInstructionsType
    from .pickup_step import PickupStep
    from .shipping_step import ShippingStep

@dataclass
class FulfillmentStartInstruction(AdditionalDataHolder, Parsable):
    """
    This type contains a set of specifications for processing a fulfillment of an order, including the type of fulfillment, shipping carrier and service, addressing details, and estimated delivery window. These instructions are derived from the buyer's and seller's eBay account preferences, the listing parameters, and the buyer's checkout selections. The seller can use them as a starting point for packaging, addressing, and shipping the order.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container provides information used by the installation provider concerning appointment details selected by the buyer.
    appointment: Optional[AppointmentDetails] = None
    # This field is reserved for internal or future use. <!-- Destination time zone. This is time zone id from Olson database. Example: America/Los_Angeles. Delivery dates are calculated relative to this time zone. -->
    destination_time_zone: Optional[str] = None
    # This field is only returned if its value is <code>true</code> and indicates that the fulfillment will be shipped via eBay's Global Shipping Program, eBay International Shipping, or the Authenticity Guarantee service program. <br><br>For more information, see the <a href="https://www.ebay.com/help/selling/shipping-items/setting-shipping-options/global-shipping-program?id=4646 " target="_blank">Global Shipping Program</a> help topic.
    ebay_supported_fulfillment: Optional[bool] = None
    # This container is only returned if the value of <strong>ebaySupportedFulfillment</strong> field is <code>true</code>. <br><br>This is the final destination address for a Global Shipping Program shipment or an eBay International Shipping shipment, which is usually the recipient's home. Sellers should not ship directly to this address; instead they should ship this package to their international shipping provider's domestic warehouse. The international shipping provider is responsible for delivery to the final destination address.<br><br>For more information, see <a href="/api-docs/user-guides/static/trading-user-guide/global-shipping-addressing.html" target="_blank">Addressing Shipments</a>.<p> <span class="tablenote"><strong>Note:</strong> For Authenticity Guarantee program shipment, this is the address of the authenticator's warehouse. The authenticator is responsible for delivery to the buyer shipping address.</span></p>
    final_destination_address: Optional[Address] = None
    # The enumeration value returned in this field indicates the method of fulfillment that will be used to deliver this set of line items (this package) to the buyer. This field will have a value of <code>SHIP_TO</code> if the <strong>ebaySupportedFulfillment</strong> field is returned with a value of <code>true</code>. See the <strong>FulfillmentInstructionsType</strong> definition for more information about different fulfillment types.
    fulfillment_instructions_type: Optional[FulfillmentInstructionsType] = None
    # This is the estimated latest date that the fulfillment will be completed. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. This field is not returned ifthe value of the <strong>fulfillmentInstructionsType</strong> field is <code>DIGITAL</code> or <code>PREPARE_FOR_PICKUP</code>.  <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    max_estimated_delivery_date: Optional[datetime.datetime] = None
    # This is the estimated earliest date that the fulfillment will be completed. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. This field is not returned if  the value of the <strong>fulfillmentInstructionsType</strong> field is <code>DIGITAL</code> or <code>PREPARE_FOR_PICKUP</code>.  <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    min_estimated_delivery_date: Optional[datetime.datetime] = None
    # This container is only returned for In-Store Pickup orders, and it indicates the specific merchant's store where the buyer will pick up the order. The In-Store Pickup feature is supported in the US, Canada, UK, Germany, and Australia marketplaces.
    pickup_step: Optional[PickupStep] = None
    # This container consists of shipping information for this fulfillment, including the shipping carrier, the shipping service option, and the shipment destination. This container is not returned if the value of the <strong>fulfillmentInstructionsType</strong> field is <code>DIGITAL</code>, or for In-Store Pickup orders. <br><br> For Click and Collect orders, the shipping destination will be a brick-and-mortar store where the buyer will pick up the order.
    shipping_step: Optional[ShippingStep] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> FulfillmentStartInstruction:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: FulfillmentStartInstruction
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return FulfillmentStartInstruction()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .address import Address
        from .appointment_details import AppointmentDetails
        from .fulfillment_instructions_type import FulfillmentInstructionsType
        from .pickup_step import PickupStep
        from .shipping_step import ShippingStep

        from .address import Address
        from .appointment_details import AppointmentDetails
        from .fulfillment_instructions_type import FulfillmentInstructionsType
        from .pickup_step import PickupStep
        from .shipping_step import ShippingStep

        fields: dict[str, Callable[[Any], None]] = {
            "appointment": lambda n : setattr(self, 'appointment', n.get_object_value(AppointmentDetails)),
            "destinationTimeZone": lambda n : setattr(self, 'destination_time_zone', n.get_str_value()),
            "ebaySupportedFulfillment": lambda n : setattr(self, 'ebay_supported_fulfillment', n.get_bool_value()),
            "finalDestinationAddress": lambda n : setattr(self, 'final_destination_address', n.get_object_value(Address)),
            "fulfillmentInstructionsType": lambda n : setattr(self, 'fulfillment_instructions_type', n.get_enum_value(FulfillmentInstructionsType)),
            "maxEstimatedDeliveryDate": lambda n : setattr(self, 'max_estimated_delivery_date', n.get_datetime_value()),
            "minEstimatedDeliveryDate": lambda n : setattr(self, 'min_estimated_delivery_date', n.get_datetime_value()),
            "pickupStep": lambda n : setattr(self, 'pickup_step', n.get_object_value(PickupStep)),
            "shippingStep": lambda n : setattr(self, 'shipping_step', n.get_object_value(ShippingStep)),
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
        writer.write_object_value("appointment", self.appointment)
        writer.write_str_value("destinationTimeZone", self.destination_time_zone)
        writer.write_bool_value("ebaySupportedFulfillment", self.ebay_supported_fulfillment)
        writer.write_object_value("finalDestinationAddress", self.final_destination_address)
        writer.write_enum_value("fulfillmentInstructionsType", self.fulfillment_instructions_type)
        writer.write_datetime_value("maxEstimatedDeliveryDate", self.max_estimated_delivery_date)
        writer.write_datetime_value("minEstimatedDeliveryDate", self.min_estimated_delivery_date)
        writer.write_object_value("pickupStep", self.pickup_step)
        writer.write_object_value("shippingStep", self.shipping_step)
        writer.write_additional_data_value(self.additional_data)
    

