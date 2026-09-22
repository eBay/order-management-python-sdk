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
    from .amount import Amount
    from .date_time import DateTime
    from .funding_source import FundingSource
    from .funding_status_enum import FundingStatusEnum

@dataclass
class MoneyMovementEntry(AdditionalDataHolder, Parsable):
    """
    This type is used to provide details on every monetary transaction that occurs in regards to an Item Not Received inquiry or eBay case.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type is used to expressed dollar amounts and the currency used.
    amount: Optional[Amount] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    date: Optional[DateTime] = None
    # This type shows the seller's funding source used for the buyer refund, or in the case where eBay issued the refund to the buyer, the seller's funding source used by eBay to recoup this refund money from the seller.
    funding_source: Optional[FundingSource] = None
    # This enumerated type is used to indicate if eBay was able to successfully 'fund' a refund to the buyer using the seller's preferred method of payment for refunds.
    funding_status: Optional[FundingStatusEnum] = None
    # This string value indicates the type of monetary transaction, such as a refund.
    type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> MoneyMovementEntry:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: MoneyMovementEntry
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return MoneyMovementEntry()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .date_time import DateTime
        from .funding_source import FundingSource
        from .funding_status_enum import FundingStatusEnum

        from .amount import Amount
        from .date_time import DateTime
        from .funding_source import FundingSource
        from .funding_status_enum import FundingStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(Amount)),
            "date": lambda n : setattr(self, 'date', n.get_object_value(DateTime)),
            "fundingSource": lambda n : setattr(self, 'funding_source', n.get_object_value(FundingSource)),
            "fundingStatus": lambda n : setattr(self, 'funding_status', n.get_enum_value(FundingStatusEnum)),
            "type": lambda n : setattr(self, 'type', n.get_str_value()),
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
        writer.write_object_value("amount", self.amount)
        writer.write_object_value("date", self.date)
        writer.write_object_value("fundingSource", self.funding_source)
        writer.write_enum_value("fundingStatus", self.funding_status)
        writer.write_str_value("type", self.type)
        writer.write_additional_data_value(self.additional_data)
    

