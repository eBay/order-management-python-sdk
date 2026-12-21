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
    from .legacy_reference import LegacyReference
    from .simple_amount import SimpleAmount

@dataclass
class RefundItem(AdditionalDataHolder, Parsable):
    """
    This type is used if the seller is issuing a refund for one or more individual order line items in a multiple line item order. Otherwise, the seller just uses the <strong>orderLevelRefundAmount</strong> container to specify the amount of the refund for the entire order.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is needed if the seller is issuing a refund for an individual order line item, and wishes to use an item ID/transaction ID pair to identify the order line item.<br><br>Either this container or the <strong>lineItemId</strong> field is needed to identify an individual order line item that will receive a refund. <br><br><span class="tablenote"><strong>Note:</strong> This container should <strong>only</strong> be used if a user is still using the legacy <a href="https://developer.ebay.com/devzone/xml/docs/reference/ebay/getorders.html" target="_blank">GetOrders</a> call of the <strong>Trading API</strong>.</span>
    legacy_reference: Optional[LegacyReference] = None
    # The unique identifier of an order line item. This identifier is created once a buyer purchases a 'Buy It Now' item or if an auction listing ends with a winning bidder. Either this field or the legacyReference container is needed to identify an individual order line item that will receive a refund. This value is returned using the getOrders method.
    line_item_id: Optional[str] = None
    # This container is used to specify the amount of the refund for the corresponding order line item. If a seller wants to issue a refund for an entire order, the seller would use the <strong>orderLevelRefundAmount</strong> container instead.
    refund_amount: Optional[SimpleAmount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RefundItem:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RefundItem
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RefundItem()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .legacy_reference import LegacyReference
        from .simple_amount import SimpleAmount

        from .legacy_reference import LegacyReference
        from .simple_amount import SimpleAmount

        fields: dict[str, Callable[[Any], None]] = {
            "legacyReference": lambda n : setattr(self, 'legacy_reference', n.get_object_value(LegacyReference)),
            "lineItemId": lambda n : setattr(self, 'line_item_id', n.get_str_value()),
            "refundAmount": lambda n : setattr(self, 'refund_amount', n.get_object_value(SimpleAmount)),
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
        writer.write_object_value("legacyReference", self.legacy_reference)
        writer.write_str_value("lineItemId", self.line_item_id)
        writer.write_object_value("refundAmount", self.refund_amount)
        writer.write_additional_data_value(self.additional_data)
    

