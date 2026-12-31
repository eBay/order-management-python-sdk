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
    from .activity_enum import ActivityEnum
    from .actor_enum import ActorEnum

@dataclass
class PaymentDisputeActivity(AdditionalDataHolder, Parsable):
    """
    This type is used by each recorded activity on a payment dispute, from creation to resolution.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The timestamp in this field shows the date/time of the payment dispute activity.<br><br>The timestamps returned here use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu. The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
    activity_date: Optional[str] = None
    # This enumeration value indicates the type of activity that occurred on the payment dispute. For example, a value of <code>DISPUTE_OPENED</code> is returned when a payment dispute is first created,  a value indicating the seller's decision on the dispute, such as <code>SELLER_CONTEST</code>, is returned when the seller makes a decision to accept or contest the dispute, and a value of <code>DISPUTE_CLOSED</code> is returned when a payment dispute is resolved. See <strong>ActivityEnum</strong> for an explanation of each of the values that may be returned here.
    activity_type: Optional[ActivityEnum] = None
    # This enumeration value indicates the actor that performed the action. Possible values include the <code>BUYER</code>, <code>SELLER</code>, <code>CS_AGENT</code> (eBay customer service), or <code>SYSTEM</code>.
    actor: Optional[ActorEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaymentDisputeActivity:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaymentDisputeActivity
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaymentDisputeActivity()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .activity_enum import ActivityEnum
        from .actor_enum import ActorEnum

        from .activity_enum import ActivityEnum
        from .actor_enum import ActorEnum

        fields: dict[str, Callable[[Any], None]] = {
            "activityDate": lambda n : setattr(self, 'activity_date', n.get_str_value()),
            "activityType": lambda n : setattr(self, 'activity_type', n.get_enum_value(ActivityEnum)),
            "actor": lambda n : setattr(self, 'actor', n.get_enum_value(ActorEnum)),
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
        writer.write_str_value("activityDate", self.activity_date)
        writer.write_enum_value("activityType", self.activity_type)
        writer.write_enum_value("actor", self.actor)
        writer.write_additional_data_value(self.additional_data)
    

