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
    from .claim_history_response import ClaimHistoryResponse
    from .date_time import DateTime
    from .inquiry_details import InquiryDetails
    from .item_details import ItemDetails
    from .resolution_estimate import ResolutionEstimate
    from .return_address import ReturnAddress
    from .user_party_enum import UserPartyEnum

@dataclass
class InquiryDetailsResponse(AdditionalDataHolder, Parsable):
    """
    The base response type for the <b>GET /post-order/v2/inquiry/{inquiryId}</b> method. This type provides full details on an INR inquiry.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type is used to expressed dollar amounts and the currency used.
    claim_amount: Optional[Amount] = None
    # The enumeration value in this field indicates why the buyer created an INR inquiry for the line item.<br/><br/>The list of enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/INRCreationReasonEnum.html">INRCreationReasonEnum</a> type definition.
    creation_reason: Optional[str] = None
    # This string value is the unique identifier of the payment transaction for the order. This field will only be returned if the payment transaction happened outside of eBay's system.
    ext_transaction_id: Optional[str] = None
    # This enumerated type lists the types of users who can possibly perform an action on an INR inquiry or a case.
    initiator: Optional[UserPartyEnum] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    inquiry_closure_date: Optional[DateTime] = None
    # This field indicates the item content related to the inquiry is hidden (the respective content is not returned). This field is returned as 'true' if the corresponding inquiry content is on hold due to eBay policy violation; false otherwise.
    inquiry_content_on_hold: Optional[bool] = None
    # Type used by the <b>inquiryDetails</b> container of the <b>GET /post-order/v2/inquiry/{inquiryId}</b> response. The <b>inquiryDetails</b> container provides details about a specific INR inquiry that is identified through a path parameter in the request.
    inquiry_details: Optional[InquiryDetails] = None
    # This type is used to provide the history of events associated with an INR inquiry or a case.
    inquiry_history_details: Optional[ClaimHistoryResponse] = None
    # The unique identifier of the INR inquiry for which details have been retrieved. All information returned in the response is relevant to this specific INR inquiry.
    inquiry_id: Optional[str] = None
    # This integer is the quantity of the line item purchased by the buyer. This value is the same value passed into the <b>claimQuantity</b> field when the INR inquiry was created. If the <b>claimQuantity</b> field was omitted when the INR inquiry was created, this value defaults to <code>1</code>. 
    inquiry_quantity: Optional[int] = None
    # This type provides information about the line item associated with the INR inquiry.
    item_details: Optional[ItemDetails] = None
    # The unique identifier of the eBay listing where the line item was purchased. This field is used in conjunction with the <b>transactionId</b> field to identify a line item that is associated with the INR inquiry.
    item_id: Optional[str] = None
    # This type defines the estimated resolution date for the inquiry.
    resolution_estimate: Optional[ResolutionEstimate] = None
    # This type provides the seller's return address and the Return Merchandise Authorization (RMA) number associated with the item (if applicable).
    return_details: Optional[ReturnAddress] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    seller_make_it_right_by_date: Optional[DateTime] = None
    # This type is used to expressed dollar amounts and the currency used.
    shipping_cost: Optional[Amount] = None
    # This enumeration value indicates the current state of the INR inquiry. <br/><br/>The list of enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/InquiryStateEnum.html">InquiryStateEnum</a> type definition.
    state: Optional[str] = None
    # This enumeration value indicates the current status of the INR inquiry.<br/><br/>The list of enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/InquiryStatusEnum.html">InquiryStatusEnum</a> type definition.
    status: Optional[str] = None
    # The unique identifier of the purchase transaction. This value is created right when the buyer is committed to buying the item, whether that  buyer uses a 'Buy it Now' capability, is the winning bidder of an auction, or the buyer's Best Offer is accepted by the seller. This field is used in conjunction with the <b>itemId</b> field to identify the line item that is associated with the INR inquiry.
    transaction_id: Optional[str] = None
    # <b>THIS FIELD IS DEPRECATED</b>.
    view_p_p_trasanction_url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InquiryDetailsResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InquiryDetailsResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InquiryDetailsResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .claim_history_response import ClaimHistoryResponse
        from .date_time import DateTime
        from .inquiry_details import InquiryDetails
        from .item_details import ItemDetails
        from .resolution_estimate import ResolutionEstimate
        from .return_address import ReturnAddress
        from .user_party_enum import UserPartyEnum

        from .amount import Amount
        from .claim_history_response import ClaimHistoryResponse
        from .date_time import DateTime
        from .inquiry_details import InquiryDetails
        from .item_details import ItemDetails
        from .resolution_estimate import ResolutionEstimate
        from .return_address import ReturnAddress
        from .user_party_enum import UserPartyEnum

        fields: dict[str, Callable[[Any], None]] = {
            "claimAmount": lambda n : setattr(self, 'claim_amount', n.get_object_value(Amount)),
            "creationReason": lambda n : setattr(self, 'creation_reason', n.get_str_value()),
            "extTransactionId": lambda n : setattr(self, 'ext_transaction_id', n.get_str_value()),
            "initiator": lambda n : setattr(self, 'initiator', n.get_enum_value(UserPartyEnum)),
            "inquiryClosureDate": lambda n : setattr(self, 'inquiry_closure_date', n.get_object_value(DateTime)),
            "inquiryContentOnHold": lambda n : setattr(self, 'inquiry_content_on_hold', n.get_bool_value()),
            "inquiryDetails": lambda n : setattr(self, 'inquiry_details', n.get_object_value(InquiryDetails)),
            "inquiryHistoryDetails": lambda n : setattr(self, 'inquiry_history_details', n.get_object_value(ClaimHistoryResponse)),
            "inquiryId": lambda n : setattr(self, 'inquiry_id', n.get_str_value()),
            "inquiryQuantity": lambda n : setattr(self, 'inquiry_quantity', n.get_int_value()),
            "itemDetails": lambda n : setattr(self, 'item_details', n.get_object_value(ItemDetails)),
            "itemId": lambda n : setattr(self, 'item_id', n.get_str_value()),
            "resolutionEstimate": lambda n : setattr(self, 'resolution_estimate', n.get_object_value(ResolutionEstimate)),
            "returnDetails": lambda n : setattr(self, 'return_details', n.get_object_value(ReturnAddress)),
            "sellerMakeItRightByDate": lambda n : setattr(self, 'seller_make_it_right_by_date', n.get_object_value(DateTime)),
            "shippingCost": lambda n : setattr(self, 'shipping_cost', n.get_object_value(Amount)),
            "state": lambda n : setattr(self, 'state', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_str_value()),
            "transactionId": lambda n : setattr(self, 'transaction_id', n.get_str_value()),
            "viewPPTrasanctionUrl": lambda n : setattr(self, 'view_p_p_trasanction_url', n.get_str_value()),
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
        writer.write_object_value("claimAmount", self.claim_amount)
        writer.write_str_value("creationReason", self.creation_reason)
        writer.write_str_value("extTransactionId", self.ext_transaction_id)
        writer.write_enum_value("initiator", self.initiator)
        writer.write_object_value("inquiryClosureDate", self.inquiry_closure_date)
        writer.write_bool_value("inquiryContentOnHold", self.inquiry_content_on_hold)
        writer.write_object_value("inquiryDetails", self.inquiry_details)
        writer.write_object_value("inquiryHistoryDetails", self.inquiry_history_details)
        writer.write_str_value("inquiryId", self.inquiry_id)
        writer.write_int_value("inquiryQuantity", self.inquiry_quantity)
        writer.write_object_value("itemDetails", self.item_details)
        writer.write_str_value("itemId", self.item_id)
        writer.write_object_value("resolutionEstimate", self.resolution_estimate)
        writer.write_object_value("returnDetails", self.return_details)
        writer.write_object_value("sellerMakeItRightByDate", self.seller_make_it_right_by_date)
        writer.write_object_value("shippingCost", self.shipping_cost)
        writer.write_str_value("state", self.state)
        writer.write_str_value("status", self.status)
        writer.write_str_value("transactionId", self.transaction_id)
        writer.write_str_value("viewPPTrasanctionUrl", self.view_p_p_trasanction_url)
        writer.write_additional_data_value(self.additional_data)
    

