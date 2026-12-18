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
    from .line_item_reference import LineItemReference

@dataclass
class ShippingTrackingDetails(AdditionalDataHolder, Parsable):
    """
    This type contains the details for creating an additional shipping fulfillment for an order that is being shipped in multiple packages. The additional shipping fulfillment is always created as a new fulfillment that coexists with the existing fulfillments for the order.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array contains the line items and quantities that are included in the package associated with the additional shipping fulfillment.
    line_items: Optional[list[LineItemReference]] = None
    # This is the actual date and time that the package associated with the additional shipping fulfillment was shipped. If this field is omitted, it will default to the current date and time.
    shipped_date: Optional[datetime.datetime] = None
    # This field is used to specify the shipping carrier used to ship the package associated with the additional shipping fulfillment.
    shipping_carrier_code: Optional[str] = None
    # This field is used to specify the shipment tracking number for the package associated with the additional shipping fulfillment.
    tracking_number: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingTrackingDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingTrackingDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingTrackingDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .line_item_reference import LineItemReference

        from .line_item_reference import LineItemReference

        fields: dict[str, Callable[[Any], None]] = {
            "lineItems": lambda n : setattr(self, 'line_items', n.get_collection_of_object_values(LineItemReference)),
            "shippedDate": lambda n : setattr(self, 'shipped_date', n.get_datetime_value()),
            "shippingCarrierCode": lambda n : setattr(self, 'shipping_carrier_code', n.get_str_value()),
            "trackingNumber": lambda n : setattr(self, 'tracking_number', n.get_str_value()),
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
        writer.write_collection_of_object_values("lineItems", self.line_items)
        writer.write_datetime_value("shippedDate", self.shipped_date)
        writer.write_str_value("shippingCarrierCode", self.shipping_carrier_code)
        writer.write_str_value("trackingNumber", self.tracking_number)
        writer.write_additional_data_value(self.additional_data)
    

