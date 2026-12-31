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

@dataclass
class PickupSlot(AdditionalDataHolder, Parsable):
    """
    This complex type defines a time window for the pickup of a package.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The date and time the pickup slot ends, formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org" target="_blank">ISO 8601</a> string, which is based on the 24-hour Coordinated Universal Time (UTC) clock.  <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2018-08-20T07:09:00.000Z</code>
    pickup_slot_end_time: Optional[str] = None
    # Seller-defined name for the pickup slot.
    pickup_slot_id: Optional[str] = None
    # The date and time the pickup slot begins, formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org" target="_blank">ISO 8601</a> UTC string.
    pickup_slot_start_time: Optional[str] = None
    # The time zone of the pickup location, returned as a <a href="https://www.iana.org/time-zones " target="_blank">Time Zone Database</a> ID (also known as an Olson time zone ID).
    pickup_slot_time_zone: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PickupSlot:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PickupSlot
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PickupSlot()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "pickupSlotEndTime": lambda n : setattr(self, 'pickup_slot_end_time', n.get_str_value()),
            "pickupSlotId": lambda n : setattr(self, 'pickup_slot_id', n.get_str_value()),
            "pickupSlotStartTime": lambda n : setattr(self, 'pickup_slot_start_time', n.get_str_value()),
            "pickupSlotTimeZone": lambda n : setattr(self, 'pickup_slot_time_zone', n.get_str_value()),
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
        writer.write_str_value("pickupSlotEndTime", self.pickup_slot_end_time)
        writer.write_str_value("pickupSlotId", self.pickup_slot_id)
        writer.write_str_value("pickupSlotStartTime", self.pickup_slot_start_time)
        writer.write_str_value("pickupSlotTimeZone", self.pickup_slot_time_zone)
        writer.write_additional_data_value(self.additional_data)
    

