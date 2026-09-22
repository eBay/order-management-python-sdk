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
    from .appeal_details import AppealDetails
    from .date_time import DateTime
    from .provisional_refund import ProvisionalRefund
    from .refund_amounts import RefundAmounts

@dataclass
class InquiryDetails(AdditionalDataHolder, Parsable):
    """
    Type used by the <b>inquiryDetails</b> container of the <b>GET /post-order/v2/inquiry/{inquiryId}</b> response. The <b>inquiryDetails</b> container provides details about a specific INR inquiry that is identified through a path parameter in the request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type provides information related to the appeal of a case decision.
    appeal_details: Optional[AppealDetails] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    creation_date: Optional[DateTime] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    escalation_date: Optional[DateTime] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    expiration_date: Optional[DateTime] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    last_buyer_resp_date: Optional[DateTime] = None
    # This type defines whether a provisional refund was issued to the buyer and whether the provisional refund was later reversed.
    provisional_refund: Optional[ProvisionalRefund] = None
    # This type provided details related to the expected and actual buyer refund amounts associated with an INR inquiry or case.
    refund_amounts: Optional[RefundAmounts] = None
    # This type is used to expressed dollar amounts and the currency used.
    refund_charge_amount: Optional[Amount] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    refund_deadline_date: Optional[DateTime] = None
    # This type is used to expressed dollar amounts and the currency used.
    total_amount: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InquiryDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InquiryDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InquiryDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .appeal_details import AppealDetails
        from .date_time import DateTime
        from .provisional_refund import ProvisionalRefund
        from .refund_amounts import RefundAmounts

        from .amount import Amount
        from .appeal_details import AppealDetails
        from .date_time import DateTime
        from .provisional_refund import ProvisionalRefund
        from .refund_amounts import RefundAmounts

        fields: dict[str, Callable[[Any], None]] = {
            "appealDetails": lambda n : setattr(self, 'appeal_details', n.get_object_value(AppealDetails)),
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_object_value(DateTime)),
            "escalationDate": lambda n : setattr(self, 'escalation_date', n.get_object_value(DateTime)),
            "expirationDate": lambda n : setattr(self, 'expiration_date', n.get_object_value(DateTime)),
            "lastBuyerRespDate": lambda n : setattr(self, 'last_buyer_resp_date', n.get_object_value(DateTime)),
            "provisionalRefund": lambda n : setattr(self, 'provisional_refund', n.get_object_value(ProvisionalRefund)),
            "refundAmounts": lambda n : setattr(self, 'refund_amounts', n.get_object_value(RefundAmounts)),
            "refundChargeAmount": lambda n : setattr(self, 'refund_charge_amount', n.get_object_value(Amount)),
            "refundDeadlineDate": lambda n : setattr(self, 'refund_deadline_date', n.get_object_value(DateTime)),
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
        writer.write_object_value("appealDetails", self.appeal_details)
        writer.write_object_value("creationDate", self.creation_date)
        writer.write_object_value("escalationDate", self.escalation_date)
        writer.write_object_value("expirationDate", self.expiration_date)
        writer.write_object_value("lastBuyerRespDate", self.last_buyer_resp_date)
        writer.write_object_value("provisionalRefund", self.provisional_refund)
        writer.write_object_value("refundAmounts", self.refund_amounts)
        writer.write_object_value("refundChargeAmount", self.refund_charge_amount)
        writer.write_object_value("refundDeadlineDate", self.refund_deadline_date)
        writer.write_object_value("totalAmount", self.total_amount)
        writer.write_additional_data_value(self.additional_data)
    

