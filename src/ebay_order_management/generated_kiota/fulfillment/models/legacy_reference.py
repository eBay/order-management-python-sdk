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
class LegacyReference(AdditionalDataHolder, Parsable):
    """
    This type is used if the seller wants to identify an order line item using the Item ID and the legacy 'Transaction ID' fields instead of using the <strong>lineitemid</strong> field in an <strong>issueRefund</strong> request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of a listing. Both the <strong>legacyItemId</strong> and <strong>legacyTransactionId</strong> fields are needed to identify an order line item.
    legacy_item_id: Optional[str] = None
    # The unique identifier of a sale/transaction in legacy APIs. A 'transaction ID' is created once a buyer either purchases a 'Buy It Now' item or is committed to purchasing the item after winning an auction or having the Best Offer accepted by the seller. This value can be found in the <strong>TransactionID</strong> field under the <strong>Transaction</strong> container in the response of the <strong>GetOrders</strong> call of the Trading API. Both the <strong>legacyItemId</strong> and <strong>legacyTransactionId</strong> fields are needed to identify an order line item.
    legacy_transaction_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LegacyReference:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LegacyReference
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LegacyReference()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "legacyItemId": lambda n : setattr(self, 'legacy_item_id', n.get_str_value()),
            "legacyTransactionId": lambda n : setattr(self, 'legacy_transaction_id', n.get_str_value()),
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
        writer.write_str_value("legacyItemId", self.legacy_item_id)
        writer.write_str_value("legacyTransactionId", self.legacy_transaction_id)
        writer.write_additional_data_value(self.additional_data)
    

