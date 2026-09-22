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
class ActionDeadlines(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>actionDeadlines</b> container, which  provides the number of remaining days that a buyer or seller has before being required to take action on an INR or Return case.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This integer value indicates the number of days that the buyer has to provide proof of return shipment before the case expires. This field is only returned for a Return case.
    days_for_buyer_to_provide_proof_of_shipment: Optional[int] = None
    # This integer value indicates the number of days that remain before the case expires.
    days_to_expire_with_response: Optional[int] = None
    # This integer value indicates the number of days that a user (buyer or seller) has to make a required response on the case before the case expires.
    days_to_expire_without_response: Optional[int] = None
    # This integer value indicates the number of remaining days that the buyer has to return an item and still expect a refund from the seller. This field is only returned for a Return case.
    days_to_return_item: Optional[int] = None
    # This integer value indicates the number of remaining days that the buyer has to file a claim.
    max_days_to_file_claim: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ActionDeadlines:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ActionDeadlines
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ActionDeadlines()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "daysForBuyerToProvideProofOfShipment": lambda n : setattr(self, 'days_for_buyer_to_provide_proof_of_shipment', n.get_int_value()),
            "daysToExpireWithResponse": lambda n : setattr(self, 'days_to_expire_with_response', n.get_int_value()),
            "daysToExpireWithoutResponse": lambda n : setattr(self, 'days_to_expire_without_response', n.get_int_value()),
            "daysToReturnItem": lambda n : setattr(self, 'days_to_return_item', n.get_int_value()),
            "maxDaysToFileClaim": lambda n : setattr(self, 'max_days_to_file_claim', n.get_int_value()),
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
        writer.write_int_value("daysForBuyerToProvideProofOfShipment", self.days_for_buyer_to_provide_proof_of_shipment)
        writer.write_int_value("daysToExpireWithResponse", self.days_to_expire_with_response)
        writer.write_int_value("daysToExpireWithoutResponse", self.days_to_expire_without_response)
        writer.write_int_value("daysToReturnItem", self.days_to_return_item)
        writer.write_int_value("maxDaysToFileClaim", self.max_days_to_file_claim)
        writer.write_additional_data_value(self.additional_data)
    

