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
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .amount import Amount
    from .refund_status_enum import RefundStatusEnum

@dataclass
class OrderRefund(AdditionalDataHolder, Parsable):
    """
    This type contains information about a refund issued for an order. This does not include line item level refunds.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field shows the refund amount for an order. This container is always returned for each refund.<br><br><span class="tablenote"><strong>Note:</strong> The refund amount shown is the seller's <em>net amount</em> received from the sale/transaction. eBay-collected tax will not be included in this amount, so the actual amount of the buyer's refund may be higher than this value.</span>
    amount: Optional[Amount] = None
    # The date and time that the refund was issued. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. This field is not returned until the refund has been issued. <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    refund_date: Optional[datetime.datetime] = None
    # Unique identifier of a refund that was initiated for an order through the <strong>issueRefund</strong> method. If the <strong>issueRefund</strong> method was used to issue one or more refunds at the line item level, these refund identifiers are returned at the line item level instead (<strong>lineItems.refunds.refundId</strong> field).<br><br> A <strong>refundId</strong> value is returned in the response of the <strong>issueRefund</strong> method, and this same value will be returned in the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorder" target="_blank">getOrder</a> and <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> responses for pending and completed refunds. For other refunds, see the <strong>refundReferenceId</strong> field.
    refund_id: Optional[str] = None
    # The eBay-generated unique identifier for the refund. This field is not returned until the refund has been issued.
    refund_reference_id: Optional[str] = None
    # This enumeration value indicates the current status of the refund to the buyer. This container is always returned for each refund.
    refund_status: Optional[RefundStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrderRefund:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrderRefund
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrderRefund()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .refund_status_enum import RefundStatusEnum

        from .amount import Amount
        from .refund_status_enum import RefundStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(Amount)),
            "refundDate": lambda n : setattr(self, 'refund_date', n.get_datetime_value()),
            "refundId": lambda n : setattr(self, 'refund_id', n.get_str_value()),
            "refundReferenceId": lambda n : setattr(self, 'refund_reference_id', n.get_str_value()),
            "refundStatus": lambda n : setattr(self, 'refund_status', n.get_enum_value(RefundStatusEnum)),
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
        writer.write_datetime_value("refundDate", self.refund_date)
        writer.write_str_value("refundId", self.refund_id)
        writer.write_str_value("refundReferenceId", self.refund_reference_id)
        writer.write_enum_value("refundStatus", self.refund_status)
        writer.write_additional_data_value(self.additional_data)
    

