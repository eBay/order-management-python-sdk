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
    from .dispute_evidence import DisputeEvidence
    from .dispute_reason_enum import DisputeReasonEnum
    from .dispute_state_enum import DisputeStateEnum
    from .evidence_request import EvidenceRequest
    from .info_from_buyer import InfoFromBuyer
    from .monetary_transaction import MonetaryTransaction
    from .order_line_items import OrderLineItems
    from .payment_dispute_outcome_detail import PaymentDisputeOutcomeDetail
    from .return_address import ReturnAddress
    from .seller_decision_enum import SellerDecisionEnum
    from .seller_response_enum import SellerResponseEnum
    from .simple_amount import SimpleAmount

@dataclass
class PaymentDispute(AdditionalDataHolder, Parsable):
    """
    This type is used by the base response of the <strong>getPaymentDispute</strong> method. The <strong>getPaymentDispute</strong> method retrieves detailed information on a specific payment dispute.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container shows the dollar value associated with the payment dispute in the currency used by the seller's marketplace.
    amount: Optional[SimpleAmount] = None
    # The value(s) returned in this array indicate the choices that the seller has when responding to the payment dispute. Once the seller has responded to the payment dispute, this field will no longer be shown, and instead, the <strong>sellerResponse</strong> field will show the decision that the seller made.
    available_choices: Optional[list[SellerDecisionEnum]] = None
    # This container is returned if the buyer is returning one or more line items in an order that is associated with the payment dispute, and that buyer has provided return shipping tracking information and/or a note about the return.
    buyer_provided: Optional[InfoFromBuyer] = None
    # This is the eBay user ID of the buyer that initiated the payment dispute.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>. </span>
    buyer_username: Optional[str] = None
    # The timestamp in this field shows the date/time when the payment dispute was closed, so this field is only returned for payment disputes in the <code>CLOSED</code> state.<br><br>The timestamps returned here use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu. The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
    closed_date: Optional[str] = None
    # This container shows any evidence that has been provided by the seller to contest the payment dispute. Evidence may include shipment tracking information, proof of authentication documentation, image(s) to proof that an item is as described, or financial documentation/invoice.<br><br>This container is only returned if the seller has provided at least one document used as evidence against the payment dispute.
    evidence: Optional[list[DisputeEvidence]] = None
    # This container is returned if one or more evidence documents are being requested from the seller.
    evidence_requests: Optional[list[EvidenceRequest]] = None
    # This array is used to identify one or more order line items associated with the payment dispute. There will always be at least one <strong>itemId</strong>/<strong>lineItemId</strong> pair returned in this array.
    line_items: Optional[list[OrderLineItems]] = None
    # This array provide details about one or more monetary transactions that occur as part of a payment dispute. This array is only returned once one or more monetary transacations occur with a payment dispute.
    monetary_transactions: Optional[list[MonetaryTransaction]] = None
    # This field shows information that the seller provides about the dispute, such as the basis for the dispute, any relevant evidence, tracking numbers, and so forth.<br><br>This field is limited to 1000 characters.
    note: Optional[str] = None
    # The timestamp in this field shows the date/time when the payment dispute was opened. This field is returned for payment disputes in all states.<br><br>The timestamps returned here use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu. The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
    open_date: Optional[str] = None
    # This is the unique identifier of the order involved in the payment dispute.
    order_id: Optional[str] = None
    # This is the unique identifier of the payment dispute. This is the same identifier that is passed in to the call URI. This identifier is automatically created by eBay once the payment dispute comes into the eBay system.
    payment_dispute_id: Optional[str] = None
    # The enumeration value in this field gives the current status of the payment dispute. The status of a payment dispute partially determines other fields that are returned in the response.
    payment_dispute_status: Optional[DisputeStateEnum] = None
    # The enumeration value in this field gives the reason why the buyer initiated the payment dispute. See <strong>DisputeReasonEnum</strong> type for a description of the supported reasons that buyers can give for initiating a payment dispute.
    reason: Optional[DisputeReasonEnum] = None
    # This container gives details about a payment dispute that has been resolved. This container is only returned for resolved/closed payment disputes.
    resolution: Optional[PaymentDisputeOutcomeDetail] = None
    # The timestamp in this field shows the date/time when the seller must response to a payment dispute, so this field is only returned for payment disputes in the <code>ACTION_NEEDED</code> state. For payment disputes that currently require action by the seller, that same seller should look at the <strong>availableChoices</strong> array to see the available actions.<br><br>The timestamps returned here use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu. The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
    respond_by_date: Optional[str] = None
    # This container gives the address where the order will be returned to. This container is returned if the seller is accepting the payment dispute and will issue a refund to the buyer once the item is returned to this address.
    return_address: Optional[ReturnAddress] = None
    # This integer value indicates the revision number of the payment dispute. Each time an action is taken against a payment dispute, this integer value increases by 1.
    revision: Optional[int] = None
    # The enumeration value returned in this field indicates how the seller has responded to the payment dispute. The seller has the option of accepting the payment dispute and agreeing to issue a refund, accepting the payment dispute and agreeing to issue a refund as long as the buyer returns the item, or contesting the payment dispute. This field is returned as soon as the seller makes an initial decision on the payment dispute.
    seller_response: Optional[SellerResponseEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaymentDispute:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaymentDispute
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaymentDispute()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .dispute_evidence import DisputeEvidence
        from .dispute_reason_enum import DisputeReasonEnum
        from .dispute_state_enum import DisputeStateEnum
        from .evidence_request import EvidenceRequest
        from .info_from_buyer import InfoFromBuyer
        from .monetary_transaction import MonetaryTransaction
        from .order_line_items import OrderLineItems
        from .payment_dispute_outcome_detail import PaymentDisputeOutcomeDetail
        from .return_address import ReturnAddress
        from .seller_decision_enum import SellerDecisionEnum
        from .seller_response_enum import SellerResponseEnum
        from .simple_amount import SimpleAmount

        from .dispute_evidence import DisputeEvidence
        from .dispute_reason_enum import DisputeReasonEnum
        from .dispute_state_enum import DisputeStateEnum
        from .evidence_request import EvidenceRequest
        from .info_from_buyer import InfoFromBuyer
        from .monetary_transaction import MonetaryTransaction
        from .order_line_items import OrderLineItems
        from .payment_dispute_outcome_detail import PaymentDisputeOutcomeDetail
        from .return_address import ReturnAddress
        from .seller_decision_enum import SellerDecisionEnum
        from .seller_response_enum import SellerResponseEnum
        from .simple_amount import SimpleAmount

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(SimpleAmount)),
            "availableChoices": lambda n : setattr(self, 'available_choices', n.get_collection_of_enum_values(SellerDecisionEnum)),
            "buyerProvided": lambda n : setattr(self, 'buyer_provided', n.get_object_value(InfoFromBuyer)),
            "buyerUsername": lambda n : setattr(self, 'buyer_username', n.get_str_value()),
            "closedDate": lambda n : setattr(self, 'closed_date', n.get_str_value()),
            "evidence": lambda n : setattr(self, 'evidence', n.get_collection_of_object_values(DisputeEvidence)),
            "evidenceRequests": lambda n : setattr(self, 'evidence_requests', n.get_collection_of_object_values(EvidenceRequest)),
            "lineItems": lambda n : setattr(self, 'line_items', n.get_collection_of_object_values(OrderLineItems)),
            "monetaryTransactions": lambda n : setattr(self, 'monetary_transactions', n.get_collection_of_object_values(MonetaryTransaction)),
            "note": lambda n : setattr(self, 'note', n.get_str_value()),
            "openDate": lambda n : setattr(self, 'open_date', n.get_str_value()),
            "orderId": lambda n : setattr(self, 'order_id', n.get_str_value()),
            "paymentDisputeId": lambda n : setattr(self, 'payment_dispute_id', n.get_str_value()),
            "paymentDisputeStatus": lambda n : setattr(self, 'payment_dispute_status', n.get_enum_value(DisputeStateEnum)),
            "reason": lambda n : setattr(self, 'reason', n.get_enum_value(DisputeReasonEnum)),
            "resolution": lambda n : setattr(self, 'resolution', n.get_object_value(PaymentDisputeOutcomeDetail)),
            "respondByDate": lambda n : setattr(self, 'respond_by_date', n.get_str_value()),
            "returnAddress": lambda n : setattr(self, 'return_address', n.get_object_value(ReturnAddress)),
            "revision": lambda n : setattr(self, 'revision', n.get_int_value()),
            "sellerResponse": lambda n : setattr(self, 'seller_response', n.get_enum_value(SellerResponseEnum)),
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
        writer.write_object_value("amount", self.amount)
        writer.write_collection_of_enum_values("availableChoices", self.available_choices)
        writer.write_object_value("buyerProvided", self.buyer_provided)
        writer.write_str_value("buyerUsername", self.buyer_username)
        writer.write_str_value("closedDate", self.closed_date)
        writer.write_collection_of_object_values("evidence", self.evidence)
        writer.write_collection_of_object_values("evidenceRequests", self.evidence_requests)
        writer.write_collection_of_object_values("lineItems", self.line_items)
        writer.write_collection_of_object_values("monetaryTransactions", self.monetary_transactions)
        writer.write_str_value("note", self.note)
        writer.write_str_value("openDate", self.open_date)
        writer.write_str_value("orderId", self.order_id)
        writer.write_str_value("paymentDisputeId", self.payment_dispute_id)
        writer.write_enum_value("paymentDisputeStatus", self.payment_dispute_status)
        writer.write_enum_value("reason", self.reason)
        writer.write_object_value("resolution", self.resolution)
        writer.write_str_value("respondByDate", self.respond_by_date)
        writer.write_object_value("returnAddress", self.return_address)
        writer.write_int_value("revision", self.revision)
        writer.write_enum_value("sellerResponse", self.seller_response)
        writer.write_additional_data_value(self.additional_data)
    

