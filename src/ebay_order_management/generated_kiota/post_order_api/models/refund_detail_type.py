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
    from .itemized_refund_detail_type import ItemizedRefundDetailType

@dataclass
class RefundDetailType(AdditionalDataHolder, Parsable):
    """
    This type is used by <b>refundDetail</b> container in the <b>POST /post-order/v2/return/{returnId}/issue_refund</b> and <b>POST /post-order/v2/return/{returnId}/mark_refund_sent</b> methods to specify the total amount of the refund, as well as an <b>itemizedRefundDetail</b> container for each refund type (refund on purchase price, refund on original shipping, or any other costs paid by the buyer). The amount(s) in the <b>itemizedRefundDetail.amount</b> field(s) should equal the amount in the <b>refundDetail.totalAmount</b> field. This type is also used by the <b>actualRefund</b> container in the response of a <b>POST /post-order/v2/return</b> method to provide information about a successful refund for a return.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type is used to expressed dollar amounts and the currency used.
    donation_amount: Optional[Amount] = None
    # This type is used to expressed dollar amounts and the currency used.
    fee_credit_amount: Optional[Amount] = None
    # This container is used to declare a refund that is being issued, or has been issued to the buyer. An <b>itemizedRefundDetail</b> container is required for each different refund type, such as purchase price and original shipping. This container is required when using the <b>POST /post-order/v2/return/{returnId}/issue_refund</b> method to issue a refund, or when using the <b>POST /post-order/v2/return/{returnId}/mark_refund_sent</b> method to mark a refund as sent. In the <b>POST /post-order/v2/return</b> and <b>GET /post-order/v2/return/{returnId}</b> methods, this container will be returned under the <b>actualRefund</b> container if a refund has occurred.
    itemized_refund_detail: Optional[list[ItemizedRefundDetailType]] = None
    # This type is used to expressed dollar amounts and the currency used.
    total_amount: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RefundDetailType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RefundDetailType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RefundDetailType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .itemized_refund_detail_type import ItemizedRefundDetailType

        from .amount import Amount
        from .itemized_refund_detail_type import ItemizedRefundDetailType

        fields: dict[str, Callable[[Any], None]] = {
            "donationAmount": lambda n : setattr(self, 'donation_amount', n.get_object_value(Amount)),
            "feeCreditAmount": lambda n : setattr(self, 'fee_credit_amount', n.get_object_value(Amount)),
            "itemizedRefundDetail": lambda n : setattr(self, 'itemized_refund_detail', n.get_collection_of_object_values(ItemizedRefundDetailType)),
            "totalAmount": lambda n : setattr(self, 'total_amount', n.get_object_value(Amount)),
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
        writer.write_object_value("donationAmount", self.donation_amount)
        writer.write_object_value("feeCreditAmount", self.fee_credit_amount)
        writer.write_collection_of_object_values("itemizedRefundDetail", self.itemized_refund_detail)
        writer.write_object_value("totalAmount", self.total_amount)
        writer.write_additional_data_value(self.additional_data)
    

