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
    from .shipment_cancellation_status_enum import ShipmentCancellationStatusEnum

@dataclass
class ShipmentCancellation(AdditionalDataHolder, Parsable):
    """
    This type defines a shipment cancellation by the date and time the cancellation request was made and the current status of the request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The time and date the request was made to cancel the shipment, formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org" target="_blank">ISO 8601</a> UTC string.
    cancellation_requested_date: Optional[str] = None
    # This enum specifies the current cancellation status of a shipment, if a cancellation request has been made.
    cancellation_status: Optional[ShipmentCancellationStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShipmentCancellation:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShipmentCancellation
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShipmentCancellation()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .shipment_cancellation_status_enum import ShipmentCancellationStatusEnum

        from .shipment_cancellation_status_enum import ShipmentCancellationStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "cancellationRequestedDate": lambda n : setattr(self, 'cancellation_requested_date', n.get_str_value()),
            "cancellationStatus": lambda n : setattr(self, 'cancellation_status', n.get_enum_value(ShipmentCancellationStatusEnum)),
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
        writer.write_str_value("cancellationRequestedDate", self.cancellation_requested_date)
        writer.write_enum_value("cancellationStatus", self.cancellation_status)
        writer.write_additional_data_value(self.additional_data)
    

