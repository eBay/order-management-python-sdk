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
    from .date_time import DateTime

@dataclass
class ShipmentTrackingDetailType(AdditionalDataHolder, Parsable):
    """
    This type is used to show detailed shipment tracking information if an INR item is being shipped to the buyer, or if the buyer is returning an item to the seller.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The name of the shipping carrier handling the shipment. This field is generally always returned with the <b>shipmentTrackingDetails</b> container unless the tracking number has yet to be provided for the order line item.
    carrier: Optional[str] = None
    # The current status of the shipment, such as delivered or still in-transit. This field is returned if it is known and available.
    current_status: Optional[str] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    estimate_from_date: Optional[DateTime] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    estimate_to_date: Optional[DateTime] = None
    # A unique identifier used to track the shipment of the order line item. This field is generally always returned with the <b>shipmentTrackingDetails</b> container unless the tracking number has yet to be provided for the order line item.
    tracking_number: Optional[str] = None
    # This field provides the URL to the shipping carrier's shipment tracking page. This field is returned if available.
    tracking_u_r_l: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShipmentTrackingDetailType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShipmentTrackingDetailType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShipmentTrackingDetailType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .date_time import DateTime

        from .date_time import DateTime

        fields: dict[str, Callable[[Any], None]] = {
            "carrier": lambda n : setattr(self, 'carrier', n.get_str_value()),
            "currentStatus": lambda n : setattr(self, 'current_status', n.get_str_value()),
            "estimateFromDate": lambda n : setattr(self, 'estimate_from_date', n.get_object_value(DateTime)),
            "estimateToDate": lambda n : setattr(self, 'estimate_to_date', n.get_object_value(DateTime)),
            "trackingNumber": lambda n : setattr(self, 'tracking_number', n.get_str_value()),
            "trackingURL": lambda n : setattr(self, 'tracking_u_r_l', n.get_str_value()),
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
        writer.write_str_value("carrier", self.carrier)
        writer.write_str_value("currentStatus", self.current_status)
        writer.write_object_value("estimateFromDate", self.estimate_from_date)
        writer.write_object_value("estimateToDate", self.estimate_to_date)
        writer.write_str_value("trackingNumber", self.tracking_number)
        writer.write_str_value("trackingURL", self.tracking_u_r_l)
        writer.write_additional_data_value(self.additional_data)
    

