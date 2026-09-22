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
    from .refund_amounts import RefundAmounts
    from .refund_type import RefundType

@dataclass
class CaseDetails(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>caseDetails</b> container that is returned in the <b>GET /post-order/v2/casemanagement/{caseId}</b> method to provide detailed information about the case.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This string value indicates what the buyer ultimately agreed to with the seller to resolve the case.
    buyer_final_accept_resolution: Optional[str] = None
    # This string value indicates what the buyer initially agreed to with the seller to resolve the case.
    buyer_init_expect_resolution: Optional[str] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    creation_date: Optional[DateTime] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    escalation_date: Optional[DateTime] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    expiration_date: Optional[DateTime] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    last_buyer_resp_date: Optional[DateTime] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    last_seller_resp_date: Optional[DateTime] = None
    # <b>THIS FIELD IS DEPRECATED</b>.
    paypal_paid: Optional[bool] = None
    # This type provided details related to the expected and actual buyer refund amounts associated with an INR inquiry or case.
    refund_amounts: Optional[RefundAmounts] = None
    # This type is used to expressed dollar amounts and the currency used.
    refund_charge_amount: Optional[Amount] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    refund_deadline_date: Optional[DateTime] = None
    # This enumeration type contains the possible types of refunds - partial or full.
    refund_type: Optional[RefundType] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CaseDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CaseDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CaseDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .date_time import DateTime
        from .refund_amounts import RefundAmounts
        from .refund_type import RefundType

        from .amount import Amount
        from .date_time import DateTime
        from .refund_amounts import RefundAmounts
        from .refund_type import RefundType

        fields: dict[str, Callable[[Any], None]] = {
            "buyerFinalAcceptResolution": lambda n : setattr(self, 'buyer_final_accept_resolution', n.get_str_value()),
            "buyerInitExpectResolution": lambda n : setattr(self, 'buyer_init_expect_resolution', n.get_str_value()),
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_object_value(DateTime)),
            "escalationDate": lambda n : setattr(self, 'escalation_date', n.get_object_value(DateTime)),
            "expirationDate": lambda n : setattr(self, 'expiration_date', n.get_object_value(DateTime)),
            "lastBuyerRespDate": lambda n : setattr(self, 'last_buyer_resp_date', n.get_object_value(DateTime)),
            "lastSellerRespDate": lambda n : setattr(self, 'last_seller_resp_date', n.get_object_value(DateTime)),
            "paypalPaid": lambda n : setattr(self, 'paypal_paid', n.get_bool_value()),
            "refundAmounts": lambda n : setattr(self, 'refund_amounts', n.get_object_value(RefundAmounts)),
            "refundChargeAmount": lambda n : setattr(self, 'refund_charge_amount', n.get_object_value(Amount)),
            "refundDeadlineDate": lambda n : setattr(self, 'refund_deadline_date', n.get_object_value(DateTime)),
            "refundType": lambda n : setattr(self, 'refund_type', n.get_enum_value(RefundType)),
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
        writer.write_str_value("buyerFinalAcceptResolution", self.buyer_final_accept_resolution)
        writer.write_str_value("buyerInitExpectResolution", self.buyer_init_expect_resolution)
        writer.write_object_value("creationDate", self.creation_date)
        writer.write_object_value("escalationDate", self.escalation_date)
        writer.write_object_value("expirationDate", self.expiration_date)
        writer.write_object_value("lastBuyerRespDate", self.last_buyer_resp_date)
        writer.write_object_value("lastSellerRespDate", self.last_seller_resp_date)
        writer.write_bool_value("paypalPaid", self.paypal_paid)
        writer.write_object_value("refundAmounts", self.refund_amounts)
        writer.write_object_value("refundChargeAmount", self.refund_charge_amount)
        writer.write_object_value("refundDeadlineDate", self.refund_deadline_date)
        writer.write_enum_value("refundType", self.refund_type)
        writer.write_additional_data_value(self.additional_data)
    

