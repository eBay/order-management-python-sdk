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

@dataclass
class ItemizedRefundDetailType(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>itemizedRefundDetail</b> container to provide details about a refund that was issued, or is in the process of being issued to the buyer. An <b>itemizedRefundDetail</b> container is required for each different refund type, such as purchase price and original shipping.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type is used to expressed dollar amounts and the currency used.
    refund_amount: Optional[Amount] = None
    # This enumerated value indicates the type of refund. When issuing a refund through the <b>POST /post-order/v2/return/{returnId}/issue_refund</b> method, or if marking a refund as sent with the <b>POST /post-order/v2/return/{returnId}/mark_refund_sent</b> method, the seller must use a separate <b>itemizedRefundDetail</b> container for each refund type, such as one for the purchase price, and one for original shipping.<br/><br/>The supported enumeration values representing refund fee types are defined in the <a href="/devzone/post-order/types/RefundFeeTypeEnum.html">RefundFeeTypeEnum</a> type definition.
    refund_fee_type: Optional[str] = None
    # <b>THIS FIELD IS DEPRECATED. DO NOT USE.
    restocking_fee_percentage: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ItemizedRefundDetailType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ItemizedRefundDetailType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ItemizedRefundDetailType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "refundAmount": lambda n : setattr(self, 'refund_amount', n.get_object_value(Amount)),
            "refundFeeType": lambda n : setattr(self, 'refund_fee_type', n.get_str_value()),
            "restockingFeePercentage": lambda n : setattr(self, 'restocking_fee_percentage', n.get_str_value()),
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
        writer.write_object_value("refundAmount", self.refund_amount)
        writer.write_str_value("refundFeeType", self.refund_fee_type)
        writer.write_str_value("restockingFeePercentage", self.restocking_fee_percentage)
        writer.write_additional_data_value(self.additional_data)
    

