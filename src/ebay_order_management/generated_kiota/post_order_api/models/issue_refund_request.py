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
    from .refund_detail_type import RefundDetailType
    from .text import Text

@dataclass
class IssueRefundRequest(AdditionalDataHolder, Parsable):
    """
    The base request type for the <b>POST /post-order/v2/return/{returnId}/issue_refund</b> method, which is used to issue a refund to the buyer for a returned item.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type is used by all containers that consist of text that is input by the buyer or seller.
    comments: Optional[Text] = None
    # This type is used by <b>refundDetail</b> container in the <b>POST /post-order/v2/return/{returnId}/issue_refund</b> and <b>POST /post-order/v2/return/{returnId}/mark_refund_sent</b> methods to specify the total amount of the refund, as well as an <b>itemizedRefundDetail</b> container for each refund type (refund on purchase price, refund on original shipping, or any other costs paid by the buyer). The amount(s) in the <b>itemizedRefundDetail.amount</b> field(s) should equal the amount in the <b>refundDetail.totalAmount</b> field. This type is also used by the <b>actualRefund</b> container in the response of a <b>POST /post-order/v2/return</b> method to provide information about a successful refund for a return.
    refund_detail: Optional[RefundDetailType] = None
    # This field should be included and set to <code>true</code> if the seller wants to relist/restock the returned item automatically after the refund operation succeeds. <br/><br/>Sellers can check the eligibility for an item to be relisted by calling <a href="/devzone/post-order/post-order_v2_return-returnId__get.html#Response.detail.itemDetail.relistStatus">Get Return</a>. In the response, check the <b>itemDetail.relistStatus</b> field for eligibility. This field will also show the status of a relist request as either <code>SUCCESS</code> (the relist succeeded) or <code>FAILED</code> (the relist request did not succeed).  <br/><br/>If the relist request succeeds, call <a href="/devzone/post-order/post-order_v2_return-returnId__get.html#Response.detail.itemDetail.relistedItemId">Get Return</a> and check the <b>itemDetail.relistedItemId</b> to get the listing ID of the newly relisted item (the ID should match the ID of the original item listing).
    relist_item: Optional[bool] = None
    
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
        from .refund_detail_type import RefundDetailType
        from .text import Text

        from .refund_detail_type import RefundDetailType
        from .text import Text

        fields: dict[str, Callable[[Any], None]] = {
            "comments": lambda n : setattr(self, 'comments', n.get_object_value(Text)),
            "refundDetail": lambda n : setattr(self, 'refund_detail', n.get_object_value(RefundDetailType)),
            "relistItem": lambda n : setattr(self, 'relist_item', n.get_bool_value()),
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
        writer.write_object_value("refundDetail", self.refund_detail)
        writer.write_bool_value("relistItem", self.relist_item)
        writer.write_additional_data_value(self.additional_data)
    

