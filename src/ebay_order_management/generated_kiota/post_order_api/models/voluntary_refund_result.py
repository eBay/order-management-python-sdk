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
    from .refund_payment_type_enum import RefundPaymentTypeEnum
    from .refund_status_enum import RefundStatusEnum

@dataclass
class VoluntaryRefundResult(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>refundResult</b> container, which shows the payment source used and status of the refund to the buyer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumerated type lists the methods that can be used to issue a buyer refund.
    refund_source: Optional[RefundPaymentTypeEnum] = None
    # This enumeration type contains the possible outcomes of a refund action initiated through the <b>POST /post-order/v2/inquiry/{inquiryId}/issue_refund</b> or <b>POST /post-order/v2/casemanagement/{caseId}/issue_refund </b> methods.
    refund_status: Optional[RefundStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VoluntaryRefundResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VoluntaryRefundResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VoluntaryRefundResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .refund_payment_type_enum import RefundPaymentTypeEnum
        from .refund_status_enum import RefundStatusEnum

        from .refund_payment_type_enum import RefundPaymentTypeEnum
        from .refund_status_enum import RefundStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "refundSource": lambda n : setattr(self, 'refund_source', n.get_enum_value(RefundPaymentTypeEnum)),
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
        writer.write_enum_value("refundSource", self.refund_source)
        writer.write_enum_value("refundStatus", self.refund_status)
        writer.write_additional_data_value(self.additional_data)
    

