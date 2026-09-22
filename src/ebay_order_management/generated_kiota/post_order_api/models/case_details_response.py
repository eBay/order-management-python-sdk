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
    from .action_deadlines import ActionDeadlines
    from .amount import Amount
    from .appeal_details import AppealDetails
    from .case_details import CaseDetails
    from .case_type_enum import CaseTypeEnum
    from .claim_history_response import ClaimHistoryResponse
    from .date_time import DateTime
    from .return_address import ReturnAddress
    from .user_party_enum import UserPartyEnum

@dataclass
class CaseDetailsResponse(AdditionalDataHolder, Parsable):
    """
    The base response type for the <b>GET /post-order/v2/casemanagement/{caseId}</b> method. This type contains detailed information about an INR or Return case.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type is used by the <b>actionDeadlines</b> container, which  provides the number of remaining days that a buyer or seller has before being required to take action on an INR or Return case.
    action_deadlines: Optional[ActionDeadlines] = None
    # This type provides information related to the appeal of a case decision.
    appeal_details: Optional[AppealDetails] = None
    # This enumeration value indicates why the buyer chose to close the case. This field is only returned if the buyer closed the case, or if the case was closed on behalf of the buyer.<br/><br/>The list of enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/CaseCloseReasonEnum.html">CaseCloseReasonEnum</a> type definition.
    buyer_closure_reason: Optional[str] = None
    # This string value is the URL for the eBay Resolution Center.
    buyer_protected_program_link: Optional[str] = None
    # This field indicates the item content related to the case is hidden (the respective content is not returned). This field is returned as 'true' if the corresponding case content is on hold due to eBay policy violation; false otherwise.
    case_content_on_hold: Optional[bool] = None
    # This type is used by the <b>caseDetails</b> container that is returned in the <b>GET /post-order/v2/casemanagement/{caseId}</b> method to provide detailed information about the case.
    case_details: Optional[CaseDetails] = None
    # This type is used to provide the history of events associated with an INR inquiry or a case.
    case_history_details: Optional[ClaimHistoryResponse] = None
    # The unique identifier of an INR or Return case.
    case_id: Optional[str] = None
    # This integer value indicates the quantity of the line item purchased by the buyer.
    case_quantity: Optional[int] = None
    # This enumeration type lists the types of cases that may be created by the buyer or seller.
    case_type: Optional[CaseTypeEnum] = None
    # This type is used to expressed dollar amounts and the currency used.
    claim_amount: Optional[Amount] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    creation_date: Optional[DateTime] = None
    # Indicates why the buyer or seller escalated an INR inquiry or a return request into a case.<br/><br/>For an INR inquiry that was escalated, the applicable values are defined in the <a href="/devzone/post-order/types/InquiryEscalationReasonEnum.html">InquiryEscalationReasonEnum</a> type definition. type.<br/><br/>For a return request that was escalated, the applicable values are defined in the <a href="/devzone/post-order/types/EscalateReasonEnum.html">EscalateReasonEnum</a> type definition.
    escalate_reason: Optional[str] = None
    # This enumerated type lists the types of users who can possibly perform an action on an INR inquiry or a case.
    escalated_by: Optional[UserPartyEnum] = None
    # This string value is the URL for the event tickets page, where electronic event tickets can be downloaded by the purchaser. This field is only returned if the case involves an event tickets order.
    event_tickets_link: Optional[str] = None
    # This string value is the unique identifier of the payment transaction for the order. This field will only be returned if the payment transaction happened outside of eBay's system.
    ext_transaction_id: Optional[str] = None
    # This integer value indicates the number of days that the buyer has to provide shipment tracking information for an item that is being returned to the seller.<br/><br/> This field is only returned for Return cases, and only if the buyer is being required to provide shipment tracking information for the item being returned.
    fsnad_days_to_add_tracking_after_shipping_item: Optional[int] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    fsnad_ship_to_seller_by_date: Optional[DateTime] = None
    # This enumerated type lists the types of users who can possibly perform an action on an INR inquiry or a case.
    initiator: Optional[UserPartyEnum] = None
    # The unique identifier of the eBay listing where the line item was purchased. This field is used in conjunction with the <b>transactionId</b> field to identify a line item that is associated with the case.
    item_id: Optional[str] = None
    # This field indicates the item related to the case is hidden (the respective content is not returned). This field is returned as 'true' if the corresponding item is on hold due to eBay policy violation; false otherwise.
    item_on_hold: Optional[bool] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    last_modified_date: Optional[DateTime] = None
    # This string value is the URL for the purchase item page. This field will be returned if available/applicable.
    pay_for_item_link: Optional[str] = None
    # This string value indicates the dollar value threshold for the signature confirmation add-on. The buyer must purchase the signature confirmation add-on for high-value items at or above this dollar value.
    price_signature_confirmation_amount: Optional[str] = None
    # This string is the URL for the recalled item page. This field will be returned if available/applicable.
    recalled_item_link: Optional[str] = None
    # This type provides the seller's return address and the Return Merchandise Authorization (RMA) number associated with the item (if applicable).
    return_details: Optional[ReturnAddress] = None
    # The unique identifier of a return. This field is only returned if the case type is a Return.
    return_id: Optional[str] = None
    # This enumeration value indicates why the seller chose to close the case. This field is only returned if the seller closed the case, or if the case was closed on behalf of the seller.<br/><br/>The list of enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/CaseCloseReasonEnum.html">CaseCloseReasonEnum</a> type definition.
    seller_closure_reason: Optional[str] = None
    # This type is used to expressed dollar amounts and the currency used.
    shipping_fee: Optional[Amount] = None
    # This enumeration value indicates the current status of the case.<br/><br/>The list of enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/CaseStatusEnum.html">CaseStatusEnum</a> type definition.
    status: Optional[str] = None
    # The unique identifier of the purchase transaction. This value is created right when the buyer is committed to buying the item, whether that  buyer uses a 'Buy it Now' capability, is the winning bidder of an auction, or the buyer's Best Offer is accepted by the seller. This field is used in conjunction with the <b>itemId</b> field to identify the line item that is associated with the case.
    transaction_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CaseDetailsResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CaseDetailsResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CaseDetailsResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .action_deadlines import ActionDeadlines
        from .amount import Amount
        from .appeal_details import AppealDetails
        from .case_details import CaseDetails
        from .case_type_enum import CaseTypeEnum
        from .claim_history_response import ClaimHistoryResponse
        from .date_time import DateTime
        from .return_address import ReturnAddress
        from .user_party_enum import UserPartyEnum

        from .action_deadlines import ActionDeadlines
        from .amount import Amount
        from .appeal_details import AppealDetails
        from .case_details import CaseDetails
        from .case_type_enum import CaseTypeEnum
        from .claim_history_response import ClaimHistoryResponse
        from .date_time import DateTime
        from .return_address import ReturnAddress
        from .user_party_enum import UserPartyEnum

        fields: dict[str, Callable[[Any], None]] = {
            "actionDeadlines": lambda n : setattr(self, 'action_deadlines', n.get_object_value(ActionDeadlines)),
            "appealDetails": lambda n : setattr(self, 'appeal_details', n.get_object_value(AppealDetails)),
            "buyerClosureReason": lambda n : setattr(self, 'buyer_closure_reason', n.get_str_value()),
            "buyerProtectedProgramLink": lambda n : setattr(self, 'buyer_protected_program_link', n.get_str_value()),
            "caseContentOnHold": lambda n : setattr(self, 'case_content_on_hold', n.get_bool_value()),
            "caseDetails": lambda n : setattr(self, 'case_details', n.get_object_value(CaseDetails)),
            "caseHistoryDetails": lambda n : setattr(self, 'case_history_details', n.get_object_value(ClaimHistoryResponse)),
            "caseId": lambda n : setattr(self, 'case_id', n.get_str_value()),
            "caseQuantity": lambda n : setattr(self, 'case_quantity', n.get_int_value()),
            "caseType": lambda n : setattr(self, 'case_type', n.get_enum_value(CaseTypeEnum)),
            "claimAmount": lambda n : setattr(self, 'claim_amount', n.get_object_value(Amount)),
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_object_value(DateTime)),
            "escalateReason": lambda n : setattr(self, 'escalate_reason', n.get_str_value()),
            "escalatedBy": lambda n : setattr(self, 'escalated_by', n.get_enum_value(UserPartyEnum)),
            "eventTicketsLink": lambda n : setattr(self, 'event_tickets_link', n.get_str_value()),
            "extTransactionId": lambda n : setattr(self, 'ext_transaction_id', n.get_str_value()),
            "fsnadDaysToAddTrackingAfterShippingItem": lambda n : setattr(self, 'fsnad_days_to_add_tracking_after_shipping_item', n.get_int_value()),
            "fsnadShipToSellerByDate": lambda n : setattr(self, 'fsnad_ship_to_seller_by_date', n.get_object_value(DateTime)),
            "initiator": lambda n : setattr(self, 'initiator', n.get_enum_value(UserPartyEnum)),
            "itemId": lambda n : setattr(self, 'item_id', n.get_str_value()),
            "itemOnHold": lambda n : setattr(self, 'item_on_hold', n.get_bool_value()),
            "lastModifiedDate": lambda n : setattr(self, 'last_modified_date', n.get_object_value(DateTime)),
            "payForItemLink": lambda n : setattr(self, 'pay_for_item_link', n.get_str_value()),
            "priceSignatureConfirmationAmount": lambda n : setattr(self, 'price_signature_confirmation_amount', n.get_str_value()),
            "recalledItemLink": lambda n : setattr(self, 'recalled_item_link', n.get_str_value()),
            "returnDetails": lambda n : setattr(self, 'return_details', n.get_object_value(ReturnAddress)),
            "returnId": lambda n : setattr(self, 'return_id', n.get_str_value()),
            "sellerClosureReason": lambda n : setattr(self, 'seller_closure_reason', n.get_str_value()),
            "shippingFee": lambda n : setattr(self, 'shipping_fee', n.get_object_value(Amount)),
            "status": lambda n : setattr(self, 'status', n.get_str_value()),
            "transactionId": lambda n : setattr(self, 'transaction_id', n.get_str_value()),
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
        writer.write_object_value("actionDeadlines", self.action_deadlines)
        writer.write_object_value("appealDetails", self.appeal_details)
        writer.write_str_value("buyerClosureReason", self.buyer_closure_reason)
        writer.write_str_value("buyerProtectedProgramLink", self.buyer_protected_program_link)
        writer.write_bool_value("caseContentOnHold", self.case_content_on_hold)
        writer.write_object_value("caseDetails", self.case_details)
        writer.write_object_value("caseHistoryDetails", self.case_history_details)
        writer.write_str_value("caseId", self.case_id)
        writer.write_int_value("caseQuantity", self.case_quantity)
        writer.write_enum_value("caseType", self.case_type)
        writer.write_object_value("claimAmount", self.claim_amount)
        writer.write_object_value("creationDate", self.creation_date)
        writer.write_str_value("escalateReason", self.escalate_reason)
        writer.write_enum_value("escalatedBy", self.escalated_by)
        writer.write_str_value("eventTicketsLink", self.event_tickets_link)
        writer.write_str_value("extTransactionId", self.ext_transaction_id)
        writer.write_int_value("fsnadDaysToAddTrackingAfterShippingItem", self.fsnad_days_to_add_tracking_after_shipping_item)
        writer.write_object_value("fsnadShipToSellerByDate", self.fsnad_ship_to_seller_by_date)
        writer.write_enum_value("initiator", self.initiator)
        writer.write_str_value("itemId", self.item_id)
        writer.write_bool_value("itemOnHold", self.item_on_hold)
        writer.write_object_value("lastModifiedDate", self.last_modified_date)
        writer.write_str_value("payForItemLink", self.pay_for_item_link)
        writer.write_str_value("priceSignatureConfirmationAmount", self.price_signature_confirmation_amount)
        writer.write_str_value("recalledItemLink", self.recalled_item_link)
        writer.write_object_value("returnDetails", self.return_details)
        writer.write_str_value("returnId", self.return_id)
        writer.write_str_value("sellerClosureReason", self.seller_closure_reason)
        writer.write_object_value("shippingFee", self.shipping_fee)
        writer.write_str_value("status", self.status)
        writer.write_str_value("transactionId", self.transaction_id)
        writer.write_additional_data_value(self.additional_data)
    

