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
    from .voluntary_refund_result import VoluntaryRefundResult

@dataclass
class VoluntaryRefundResponse(AdditionalDataHolder, Parsable):
    """
    This type is used by the base responses of the <b>POST /post-order/v2/inquiry/{inquiryId}/issue_refund</b> and <b>POST /post-order/v2/casemanagement/{caseId}/issue_refund</b> methods to indicate the result of a refund action.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type is used by the <b>refundResult</b> container, which shows the payment source used and status of the refund to the buyer.
    refund_result: Optional[VoluntaryRefundResult] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VoluntaryRefundResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VoluntaryRefundResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VoluntaryRefundResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .voluntary_refund_result import VoluntaryRefundResult

        from .voluntary_refund_result import VoluntaryRefundResult

        fields: dict[str, Callable[[Any], None]] = {
            "refundResult": lambda n : setattr(self, 'refund_result', n.get_object_value(VoluntaryRefundResult)),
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
        writer.write_object_value("refundResult", self.refund_result)
        writer.write_additional_data_value(self.additional_data)
    

