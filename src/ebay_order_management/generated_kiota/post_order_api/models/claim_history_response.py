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
    from .claim_history_event_model import ClaimHistoryEventModel
    from .shipment_tracking_detail_type import ShipmentTrackingDetailType

@dataclass
class ClaimHistoryResponse(AdditionalDataHolder, Parsable):
    """
    This type is used to provide the history of events associated with an INR inquiry or a case.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array contains one or more events or actions associated with an INR inquiry or a case.
    history: Optional[list[ClaimHistoryEventModel]] = None
    # This type is used to show detailed shipment tracking information if an INR item is being shipped to the buyer, or if the buyer is returning an item to the seller.
    shipment_tracking_details: Optional[ShipmentTrackingDetailType] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClaimHistoryResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClaimHistoryResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClaimHistoryResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .claim_history_event_model import ClaimHistoryEventModel
        from .shipment_tracking_detail_type import ShipmentTrackingDetailType

        from .claim_history_event_model import ClaimHistoryEventModel
        from .shipment_tracking_detail_type import ShipmentTrackingDetailType

        fields: dict[str, Callable[[Any], None]] = {
            "history": lambda n : setattr(self, 'history', n.get_collection_of_object_values(ClaimHistoryEventModel)),
            "shipmentTrackingDetails": lambda n : setattr(self, 'shipment_tracking_details', n.get_object_value(ShipmentTrackingDetailType)),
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
        writer.write_collection_of_object_values("history", self.history)
        writer.write_object_value("shipmentTrackingDetails", self.shipment_tracking_details)
        writer.write_additional_data_value(self.additional_data)
    

