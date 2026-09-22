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

@dataclass
class InquirySummaryType(AdditionalDataHolder, Parsable):
    """
    This type is used to provide a summary of information on each INR inquiry that is returned in the <b>GET /post-order/v2/inquiry/search</b> response.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The eBay user ID of the buyer involved in the INR inquiry.<br><br><span class="tablenote"><b>Note:</b> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html">Data Handling Compliance</a>. </span>
    buyer: Optional[str] = None
    # This type is used to expressed dollar amounts and the currency used.
    claim_amount: Optional[Amount] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    creation_date: Optional[DateTime] = None
    # The unique identifier of the INR inquiry.
    inquiry_id: Optional[int] = None
    # This enumeration value indicates the current status of the INR inquiry.<br/><br/> If the value is <code>WAITING_SELLER_RESPONSE</code> or <code>WAITING_BUYER_RESPONSE</code>, the seller or buyer, respectively, should make sure they respond no later than the date and time found in the <b>respondByDate</b> container.<br/><br/>The list of enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/InquiryStatusEnum.html">InquiryStatusEnum</a> type definition.
    inquiry_status_enum: Optional[str] = None
    # The unique identifier of the eBay listing where the line item was purchased. This field is used in conjunction with the <b>transactionId</b> field to identify a line item that has not been received by the buyer.
    item_id: Optional[int] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    last_modified_date: Optional[DateTime] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    respond_by_date: Optional[DateTime] = None
    # The eBay user ID of the seller involved in the INR inquiry.<br><br><span class="tablenote"><b>Note:</b> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html">Data Handling Compliance</a>. </span>
    seller: Optional[str] = None
    # The unique identifier of the purchase transaction. This value is created right when the buyer is committed to buying the item, whether that  buyer uses a 'Buy it Now' capability, is the winning bidder of an auction, or the buyer's Best Offer is accepted by the seller. This field is used in conjunction with the <b>itemId</b> field to identify a line item that has not been received by the buyer.
    transaction_id: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InquirySummaryType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InquirySummaryType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InquirySummaryType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .date_time import DateTime

        from .amount import Amount
        from .date_time import DateTime

        fields: dict[str, Callable[[Any], None]] = {
            "buyer": lambda n : setattr(self, 'buyer', n.get_str_value()),
            "claimAmount": lambda n : setattr(self, 'claim_amount', n.get_object_value(Amount)),
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_object_value(DateTime)),
            "inquiryId": lambda n : setattr(self, 'inquiry_id', n.get_int_value()),
            "inquiryStatusEnum": lambda n : setattr(self, 'inquiry_status_enum', n.get_str_value()),
            "itemId": lambda n : setattr(self, 'item_id', n.get_int_value()),
            "lastModifiedDate": lambda n : setattr(self, 'last_modified_date', n.get_object_value(DateTime)),
            "respondByDate": lambda n : setattr(self, 'respond_by_date', n.get_object_value(DateTime)),
            "seller": lambda n : setattr(self, 'seller', n.get_str_value()),
            "transactionId": lambda n : setattr(self, 'transaction_id', n.get_int_value()),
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
        writer.write_str_value("buyer", self.buyer)
        writer.write_object_value("claimAmount", self.claim_amount)
        writer.write_object_value("creationDate", self.creation_date)
        writer.write_int_value("inquiryId", self.inquiry_id)
        writer.write_str_value("inquiryStatusEnum", self.inquiry_status_enum)
        writer.write_int_value("itemId", self.item_id)
        writer.write_object_value("lastModifiedDate", self.last_modified_date)
        writer.write_object_value("respondByDate", self.respond_by_date)
        writer.write_str_value("seller", self.seller)
        writer.write_int_value("transactionId", self.transaction_id)
        writer.write_additional_data_value(self.additional_data)
    

