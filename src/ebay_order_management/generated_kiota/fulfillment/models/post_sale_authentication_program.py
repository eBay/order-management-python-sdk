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
    from .authenticity_verification_reason_enum import AuthenticityVerificationReasonEnum
    from .authenticity_verification_status_enum import AuthenticityVerificationStatusEnum

@dataclass
class PostSaleAuthenticationProgram(AdditionalDataHolder, Parsable):
    """
    This type is used to provide the status and outcome of an order line item going through the Authenticity Guarantee verification process.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field indicates the result of the authenticity verification inspection on an order line item. This field is not returned when the status value of the order line item is <code>PENDING</code> or <code>PASSED</code>. The possible values returned here are <code>NOT_AUTHENTIC</code>, <code>NOT_AS_DESCRIBED</code>, <code>CUSTOMIZED</code>, <code>MISCATEGORIZED</code>, or <code>NOT_AUTHENTIC_NO_RETURN</code>.
    outcome_reason: Optional[AuthenticityVerificationReasonEnum] = None
    # The value in this field indicates whether the order line item has passed or failed the authenticity verification inspection, or if the inspection and/or results are still pending. The possible values returned here are <code>PENDING</code>, <code>PASSED</code>, <code>FAILED</code>, or <code>PASSED_WITH_EXCEPTION</code>.
    status: Optional[AuthenticityVerificationStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PostSaleAuthenticationProgram:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PostSaleAuthenticationProgram
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PostSaleAuthenticationProgram()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .authenticity_verification_reason_enum import AuthenticityVerificationReasonEnum
        from .authenticity_verification_status_enum import AuthenticityVerificationStatusEnum

        from .authenticity_verification_reason_enum import AuthenticityVerificationReasonEnum
        from .authenticity_verification_status_enum import AuthenticityVerificationStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "outcomeReason": lambda n : setattr(self, 'outcome_reason', n.get_enum_value(AuthenticityVerificationReasonEnum)),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(AuthenticityVerificationStatusEnum)),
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
        writer.write_enum_value("outcomeReason", self.outcome_reason)
        writer.write_enum_value("status", self.status)
        writer.write_additional_data_value(self.additional_data)
    

