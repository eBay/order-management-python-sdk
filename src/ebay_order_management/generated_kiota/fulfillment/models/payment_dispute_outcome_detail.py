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
    from .outcome_enum import OutcomeEnum
    from .protection_status_enum import ProtectionStatusEnum
    from .simple_amount import SimpleAmount

@dataclass
class PaymentDisputeOutcomeDetail(AdditionalDataHolder, Parsable):
    """
    This type is used by the <strong>resolution</strong> container that is returned for payment disputes that have been resolved.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container shows the amount of money in donation credits.
    donation_credit_amount: Optional[SimpleAmount] = None
    # This container will show the dollar value of any fees associated with the payment dispute. This container is only returned if there are fees associated with the payment dispute.
    fees: Optional[SimpleAmount] = None
    # This container shows the amount of money that the seller is protected against in a payment dispute under eBay's seller protection policy.
    protected_amount: Optional[SimpleAmount] = None
    # This enumeration value indicates if the seller is fully protected, partially protected, or not protected by eBay for the payment dispute. This field is always returned once the payment dispute is resolved.
    protection_status: Optional[ProtectionStatusEnum] = None
    # The enumeration value returned in this field indicates the outcome of the payment dispute for the seller. This field is always returned once the payment dispute is resolved.
    reason_for_closure: Optional[OutcomeEnum] = None
    # This container shows the dollar amount being recouped from the seller. This container is empty if the seller wins the payment dispute or if the seller is fully protected by eBay's seller protection policy.
    recoup_amount: Optional[SimpleAmount] = None
    # This container shows the amount of money in selling fee credits due back to the seller after a payment dispute is settled.
    total_fee_credit: Optional[SimpleAmount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaymentDisputeOutcomeDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaymentDisputeOutcomeDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaymentDisputeOutcomeDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .outcome_enum import OutcomeEnum
        from .protection_status_enum import ProtectionStatusEnum
        from .simple_amount import SimpleAmount

        from .outcome_enum import OutcomeEnum
        from .protection_status_enum import ProtectionStatusEnum
        from .simple_amount import SimpleAmount

        fields: dict[str, Callable[[Any], None]] = {
            "donationCreditAmount": lambda n : setattr(self, 'donation_credit_amount', n.get_object_value(SimpleAmount)),
            "fees": lambda n : setattr(self, 'fees', n.get_object_value(SimpleAmount)),
            "protectedAmount": lambda n : setattr(self, 'protected_amount', n.get_object_value(SimpleAmount)),
            "protectionStatus": lambda n : setattr(self, 'protection_status', n.get_enum_value(ProtectionStatusEnum)),
            "reasonForClosure": lambda n : setattr(self, 'reason_for_closure', n.get_enum_value(OutcomeEnum)),
            "recoupAmount": lambda n : setattr(self, 'recoup_amount', n.get_object_value(SimpleAmount)),
            "totalFeeCredit": lambda n : setattr(self, 'total_fee_credit', n.get_object_value(SimpleAmount)),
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
        writer.write_object_value("donationCreditAmount", self.donation_credit_amount)
        writer.write_object_value("fees", self.fees)
        writer.write_object_value("protectedAmount", self.protected_amount)
        writer.write_enum_value("protectionStatus", self.protection_status)
        writer.write_enum_value("reasonForClosure", self.reason_for_closure)
        writer.write_object_value("recoupAmount", self.recoup_amount)
        writer.write_object_value("totalFeeCredit", self.total_fee_credit)
        writer.write_additional_data_value(self.additional_data)
    

