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
    from .dispute_reason_enum import DisputeReasonEnum
    from .dispute_state_enum import DisputeStateEnum
    from .simple_amount import SimpleAmount

@dataclass
class PaymentDisputeSummary(AdditionalDataHolder, Parsable):
    """
    This type is used by each payment dispute that is returned with the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-payment_dispute-getpaymentdisputesummaries" target="_blank ">getPaymentDisputeSummaries</a> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container shows the dollar value associated with the payment dispute in the currency used by the seller's marketplace. This container is returned for all payment disputes returned in the response.
    amount: Optional[SimpleAmount] = None
    # This is the buyer's eBay user ID. This field is returned for all payment disputes returned in the response.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>. </span>
    buyer_username: Optional[str] = None
    # The timestamp in this field shows the date/time when the payment dispute was closed, so this field is only returned for payment disputes in the <code>CLOSED</code> state.<br><br>The timestamps returned here use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu. The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
    closed_date: Optional[str] = None
    # The timestamp in this field shows the date/time when the payment dispute was opened. This field is returned for payment disputes in all states.<br><br>The timestamps returned here use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu. The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
    open_date: Optional[str] = None
    # This is the unique identifier of the order involved in the payment dispute.
    order_id: Optional[str] = None
    # This is the unique identifier of the payment dispute. This identifier is automatically created by eBay once the payment dispute comes into the eBay system. This identifier is passed in at the end of the <strong>getPaymentDispute</strong> call URI to retrieve a specific payment dispute. The <strong>getPaymentDispute</strong> method returns more details about a payment dispute than the <strong>getPaymentDisputeSummaries</strong> method.
    payment_dispute_id: Optional[str] = None
    # The enumeration value in this field gives the current status of the payment dispute.
    payment_dispute_status: Optional[DisputeStateEnum] = None
    # The enumeration value in this field gives the reason why the buyer initiated the payment dispute. See <strong>DisputeReasonEnum</strong> type for a description of the supported reasons that buyers can give for initiating a payment dispute.
    reason: Optional[DisputeReasonEnum] = None
    # The timestamp in this field shows the date/time when the seller must response to a payment dispute, so this field is only returned for payment disputes in the <code>ACTION_NEEDED</code> state. For payment disputes that require action by the seller, that same seller must call <strong>getPaymentDispute</strong> to see the next action(s) that they can take against the payment dispute.<br><br>The timestamps returned here use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu. The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
    respond_by_date: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaymentDisputeSummary:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaymentDisputeSummary
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaymentDisputeSummary()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .dispute_reason_enum import DisputeReasonEnum
        from .dispute_state_enum import DisputeStateEnum
        from .simple_amount import SimpleAmount

        from .dispute_reason_enum import DisputeReasonEnum
        from .dispute_state_enum import DisputeStateEnum
        from .simple_amount import SimpleAmount

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(SimpleAmount)),
            "buyerUsername": lambda n : setattr(self, 'buyer_username', n.get_str_value()),
            "closedDate": lambda n : setattr(self, 'closed_date', n.get_str_value()),
            "openDate": lambda n : setattr(self, 'open_date', n.get_str_value()),
            "orderId": lambda n : setattr(self, 'order_id', n.get_str_value()),
            "paymentDisputeId": lambda n : setattr(self, 'payment_dispute_id', n.get_str_value()),
            "paymentDisputeStatus": lambda n : setattr(self, 'payment_dispute_status', n.get_enum_value(DisputeStateEnum)),
            "reason": lambda n : setattr(self, 'reason', n.get_enum_value(DisputeReasonEnum)),
            "respondByDate": lambda n : setattr(self, 'respond_by_date', n.get_str_value()),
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
        writer.write_str_value("buyerUsername", self.buyer_username)
        writer.write_str_value("closedDate", self.closed_date)
        writer.write_str_value("openDate", self.open_date)
        writer.write_str_value("orderId", self.order_id)
        writer.write_str_value("paymentDisputeId", self.payment_dispute_id)
        writer.write_enum_value("paymentDisputeStatus", self.payment_dispute_status)
        writer.write_enum_value("reason", self.reason)
        writer.write_str_value("respondByDate", self.respond_by_date)
        writer.write_additional_data_value(self.additional_data)
    

