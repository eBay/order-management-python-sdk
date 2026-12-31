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
    from .reason_for_refund_enum import ReasonForRefundEnum
    from .refund_item import RefundItem
    from .simple_amount import SimpleAmount

@dataclass
class IssueRefundRequest(AdditionalDataHolder, Parsable):
    """
    The base type used by the request payload of the <strong>issueRefund</strong> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This free-text field allows the seller to clarify why the refund is being issued to the buyer. <br><br><strong>Max Length</strong>: 1000
    comment: Optional[str] = None
    # This container is used to specify the amount of the refund for the entire order. If a seller wants to issue a refund for an individual line item within a multiple line item order, the seller would use the <strong>refundItems</strong> array instead.
    order_level_refund_amount: Optional[SimpleAmount] = None
    # The enumeration value passed in this field indicates the reason for the refund. One of the defined enumeration values in the <strong>ReasonForRefundEnum</strong> type must be used.<br><br>This field is required, and it is highly recommended that sellers use the correct refund reason, especially in the case of a buyer-requested cancellation or 'buyer remorse' return to indicate that there was nothing wrong with the item(s) or with the shipment of the order.<br><br><span class="tablenote"><strong>Note:</strong> If issuing refunds for more than one order line item, keep in mind that the refund reason must be the same for each of the order line items. If the refund reason is different for one or more order line items in an order, the seller would need to make separate <strong>issueRefund</strong> calls, one for each refund reason. </span>
    reason_for_refund: Optional[ReasonForRefundEnum] = None
    # The <strong>refundItems</strong> array is only required if the seller is issuing a refund for one or more individual order line items in a multiple line item order. Otherwise, the seller just uses the <strong>orderLevelRefundAmount</strong> container to specify the amount of the refund for the entire order.
    refund_items: Optional[list[RefundItem]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> IssueRefundRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: IssueRefundRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return IssueRefundRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .reason_for_refund_enum import ReasonForRefundEnum
        from .refund_item import RefundItem
        from .simple_amount import SimpleAmount

        from .reason_for_refund_enum import ReasonForRefundEnum
        from .refund_item import RefundItem
        from .simple_amount import SimpleAmount

        fields: dict[str, Callable[[Any], None]] = {
            "comment": lambda n : setattr(self, 'comment', n.get_str_value()),
            "orderLevelRefundAmount": lambda n : setattr(self, 'order_level_refund_amount', n.get_object_value(SimpleAmount)),
            "reasonForRefund": lambda n : setattr(self, 'reason_for_refund', n.get_enum_value(ReasonForRefundEnum)),
            "refundItems": lambda n : setattr(self, 'refund_items', n.get_collection_of_object_values(RefundItem)),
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
        writer.write_str_value("comment", self.comment)
        writer.write_object_value("orderLevelRefundAmount", self.order_level_refund_amount)
        writer.write_enum_value("reasonForRefund", self.reason_for_refund)
        writer.write_collection_of_object_values("refundItems", self.refund_items)
        writer.write_additional_data_value(self.additional_data)
    

