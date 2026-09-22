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
    from .request_type_enum import RequestTypeEnum
    from .return_type_enum import ReturnTypeEnum
    from .text import Text

@dataclass
class ReturnRequestType(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>returnRequest</b> container that is used in numerous methods to provide details about the buyer's return request, including the order line item (and quantity) that is being returned and the reason for the return.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumeration value indicates the shipping carrier that will be used to ship the return item.<br/><br/>The supported enumeration values representing shipping carriers are defined in the <a href="/devzone/post-order/types/ShippingCarrierEnum.html">ShippingCarrierEnum</a> type definition.
    carrier: Optional[str] = None
    # This type is used by all containers that consist of text that is input by the buyer or seller.
    comments: Optional[Text] = None
    # The unique identifier of the eBay listing where the item was purchased. This field is used in conjunction with the <b>transactionId</b> field to identify a line item within an order.
    item_id: Optional[str] = None
    # This enumerated value indicates the buyer's reason for creating a return request or draft.<br/><br/>The supported enumeration values representing valid return reasons are defined in the <a href="/devzone/post-order/types/ReturnReasonEnum.html">ReturnReasonEnum</a> type definition.
    reason: Optional[str] = None
    # This enumerated type allows a user to differentiate between a return request and a return request draft.
    request_type: Optional[RequestTypeEnum] = None
    # This integer value indicates the quantity of the line item being returned. This number is generally <code>1</code>, unless the buyer bought multiple quantity of the item in a multiple-quantity, fixed-price listing. This value defaults to <code>1</code> if this field is omitted when a return is created.
    return_quantity: Optional[int] = None
    # The unique identifier for the purchase of a item. This value is created right when the buyer is committed to buying the item, whether that  buyer uses a 'Buy it Now' capability, is the winning bidder of an auction, or the buyer's Best Offer is accepted by the seller. This field is used in conjunction with the <b>itemId</b> field to identify a line item within an order.
    transaction_id: Optional[str] = None
    # This enumerated type lists the possible values that the buyer can pass in the <b>type</b> field when the buyer is creating a return request or draft with the <b>POST /post-order/v2/return</b> or <b>POST /post-order/v2/return/draft</b> methods. <p class="tablenote"><b>Note:</b> Currently, <code>MONEY_BACK</code> is the only supported value.</p>
    type: Optional[ReturnTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReturnRequestType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReturnRequestType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReturnRequestType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .request_type_enum import RequestTypeEnum
        from .return_type_enum import ReturnTypeEnum
        from .text import Text

        from .request_type_enum import RequestTypeEnum
        from .return_type_enum import ReturnTypeEnum
        from .text import Text

        fields: dict[str, Callable[[Any], None]] = {
            "carrier": lambda n : setattr(self, 'carrier', n.get_str_value()),
            "comments": lambda n : setattr(self, 'comments', n.get_object_value(Text)),
            "itemId": lambda n : setattr(self, 'item_id', n.get_str_value()),
            "reason": lambda n : setattr(self, 'reason', n.get_str_value()),
            "requestType": lambda n : setattr(self, 'request_type', n.get_enum_value(RequestTypeEnum)),
            "returnQuantity": lambda n : setattr(self, 'return_quantity', n.get_int_value()),
            "transactionId": lambda n : setattr(self, 'transaction_id', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(ReturnTypeEnum)),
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
        writer.write_str_value("carrier", self.carrier)
        writer.write_object_value("comments", self.comments)
        writer.write_str_value("itemId", self.item_id)
        writer.write_str_value("reason", self.reason)
        writer.write_enum_value("requestType", self.request_type)
        writer.write_int_value("returnQuantity", self.return_quantity)
        writer.write_str_value("transactionId", self.transaction_id)
        writer.write_enum_value("type", self.type)
        writer.write_additional_data_value(self.additional_data)
    

