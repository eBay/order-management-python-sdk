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
    from .money_movement_entries import MoneyMovementEntries
    from .user_party_enum import UserPartyEnum

@dataclass
class ClaimHistoryEventModel(AdditionalDataHolder, Parsable):
    """
    This type is used to provide information about each event or action that has occurred with a particular INR inquiry or case.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This string value indicates the action initiated by one of the parties involved with the INR inquiry or case.
    action: Optional[str] = None
    # This enumerated type lists the types of users who can possibly perform an action on an INR inquiry or a case.
    actor: Optional[UserPartyEnum] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    date: Optional[DateTime] = None
    # A text-based description of this event or action. This field is returned if available.
    description: Optional[str] = None
    # This type is used to provide details on any monetary transactions that occur in association with an INR inquiry or a case.
    money_movement: Optional[MoneyMovementEntries] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ClaimHistoryEventModel:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ClaimHistoryEventModel
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ClaimHistoryEventModel()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .date_time import DateTime
        from .money_movement_entries import MoneyMovementEntries
        from .user_party_enum import UserPartyEnum

        from .date_time import DateTime
        from .money_movement_entries import MoneyMovementEntries
        from .user_party_enum import UserPartyEnum

        fields: dict[str, Callable[[Any], None]] = {
            "action": lambda n : setattr(self, 'action', n.get_str_value()),
            "actor": lambda n : setattr(self, 'actor', n.get_enum_value(UserPartyEnum)),
            "date": lambda n : setattr(self, 'date', n.get_object_value(DateTime)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "moneyMovement": lambda n : setattr(self, 'money_movement', n.get_object_value(MoneyMovementEntries)),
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
        writer.write_str_value("action", self.action)
        writer.write_enum_value("actor", self.actor)
        writer.write_object_value("date", self.date)
        writer.write_str_value("description", self.description)
        writer.write_object_value("moneyMovement", self.money_movement)
        writer.write_additional_data_value(self.additional_data)
    

