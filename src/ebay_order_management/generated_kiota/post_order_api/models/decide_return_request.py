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
    from .decision_enum import DecisionEnum
    from .text import Text

@dataclass
class DecideReturnRequest(AdditionalDataHolder, Parsable):
    """
    The base request type of the <b>POST /post-order/v2/return/{returnId}/decide</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type is used by all containers that consist of text that is input by the buyer or seller.
    comments: Optional[Text] = None
    # This enumerated type lists all values that can be passed in the <b>decision</b> field of the <b>POST /post-order/v2/return/{returnId}/decide</b> request. With the values supported in the <b>decision</b> field, the seller can offer the return option to the buyer, approve or decline a return request, offer a partial refund to the buyer, or provide a Return Merchandise Authorization (RMA) number to the buyer. There are only a few supported values for a buyer, and these are discussed in the descriptions below.
    decision: Optional[DecisionEnum] = None
    # The seller can include this field and set it to <code>true</code> if they are OK with the buyer keeping the original item they received, and not requiring them to return the item. A seller may choose to do this in the case of a SNAD item or if the buyer is claiming that the item arrived damaged or was missing parts. <br/><br/><b>Default:</b> <code>false</code>
    keep_original_item: Optional[bool] = None
    # This type is used to expressed dollar amounts and the currency used.
    partial_refund_amount: Optional[Amount] = None
    # This field is conditionally required if the seller is using the <b>POST /post-order/v2/return/{returnId}/decide</b> method to provide a return merchandise authorization (RMA) to the buyer. The RMA value cannot be validated by eBay, so the seller should pay close attention to ensure that the RMA is accurate. If an RMA is provided in this field, the <b>decision</b> value should be <code>PROVIDE_RMA</code>.
    r_m_a_number: Optional[str] = None
    # If set to <code>true</code>, it indicates that the seller provided an RMA number to the buyer for processing of the return.  <br/><br/><b>Default:</b> <code>false</code>
    r_m_a_provided: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DecideReturnRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DecideReturnRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DecideReturnRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .decision_enum import DecisionEnum
        from .text import Text

        from .amount import Amount
        from .decision_enum import DecisionEnum
        from .text import Text

        fields: dict[str, Callable[[Any], None]] = {
            "comments": lambda n : setattr(self, 'comments', n.get_object_value(Text)),
            "decision": lambda n : setattr(self, 'decision', n.get_enum_value(DecisionEnum)),
            "keepOriginalItem": lambda n : setattr(self, 'keep_original_item', n.get_bool_value()),
            "partialRefundAmount": lambda n : setattr(self, 'partial_refund_amount', n.get_object_value(Amount)),
            "RMANumber": lambda n : setattr(self, 'r_m_a_number', n.get_str_value()),
            "rMAProvided": lambda n : setattr(self, 'r_m_a_provided', n.get_bool_value()),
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
        writer.write_object_value("comments", self.comments)
        writer.write_enum_value("decision", self.decision)
        writer.write_bool_value("keepOriginalItem", self.keep_original_item)
        writer.write_object_value("partialRefundAmount", self.partial_refund_amount)
        writer.write_str_value("RMANumber", self.r_m_a_number)
        writer.write_bool_value("rMAProvided", self.r_m_a_provided)
        writer.write_additional_data_value(self.additional_data)
    

