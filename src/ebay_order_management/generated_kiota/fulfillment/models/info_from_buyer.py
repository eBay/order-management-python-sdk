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
    from .tracking_info import TrackingInfo

@dataclass
class InfoFromBuyer(AdditionalDataHolder, Parsable):
    """
    This container is returned if the buyer is returning one or more line items in an order that is associated with the payment dispute, and that buyer has provided return shipping tracking information and/or a note about the return.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # When the value of this field is <code>true</code> it indicates that the buyer's note regarding the payment dispute (i.e., the <strong>buyerProvided.note</strong> field,) is on hold. When this is the case, the <strong>buyerProvided.note</strong> field will not be returned.<br><br>When the value of this field is <code>false</code>, it is not returned.
    content_on_hold: Optional[bool] = None
    # This field shows any note that was left by the buyer in regard to the dispute.
    note: Optional[str] = None
    # This array shows shipment tracking information for one or more shipping packages being returned to the buyer after a payment dispute.
    return_shipment_tracking: Optional[list[TrackingInfo]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InfoFromBuyer:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InfoFromBuyer
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InfoFromBuyer()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .tracking_info import TrackingInfo

        from .tracking_info import TrackingInfo

        fields: dict[str, Callable[[Any], None]] = {
            "contentOnHold": lambda n : setattr(self, 'content_on_hold', n.get_bool_value()),
            "note": lambda n : setattr(self, 'note', n.get_str_value()),
            "returnShipmentTracking": lambda n : setattr(self, 'return_shipment_tracking', n.get_collection_of_object_values(TrackingInfo)),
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
        writer.write_bool_value("contentOnHold", self.content_on_hold)
        writer.write_str_value("note", self.note)
        writer.write_collection_of_object_values("returnShipmentTracking", self.return_shipment_tracking)
        writer.write_additional_data_value(self.additional_data)
    

