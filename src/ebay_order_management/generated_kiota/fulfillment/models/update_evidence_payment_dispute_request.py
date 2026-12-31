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
    from .evidence_type_enum import EvidenceTypeEnum
    from .file_evidence import FileEvidence
    from .order_line_items import OrderLineItems

@dataclass
class UpdateEvidencePaymentDisputeRequest(AdditionalDataHolder, Parsable):
    """
    This type is used by the request payload of the <strong>updateEvidence</strong> method. The <strong>updateEvidence</strong> method is used to update an existing evidence set against a payment dispute with one or more evidence files.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the evidence set that is being updated with one or more new evidence files.<br><br> This ID is returned under the <strong>evidence</strong> array in the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-payment_dispute-getpaymentdispute" target="_blank ">getPaymentDispute</a> response.
    evidence_id: Optional[str] = None
    # This field is used to indicate the type of evidence being provided through one or more evidence files. All evidence files (if more than one) should be associated with the evidence type passed in this field.<br><br>See the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-payment_dispute-addevidence.evidencetypeenum" target="_blank ">EvidenceTypeEnum</a> type for the supported evidence types.
    evidence_type: Optional[EvidenceTypeEnum] = None
    # This array is used to specify one or more evidence files that will be added to the evidence set associated with a payment dispute. At least one evidence file must be specified in the <strong>files</strong> array.<br><br> The unique identifier of an evidence file is returned in the response payload of the <strong>uploadEvidence</strong> method.
    files: Optional[list[FileEvidence]] = None
    # This required array identifies the order line item(s) for which the evidence file(s) will be applicable. <br><Br>These values are returned under the <strong>evidenceRequests.lineItems</strong> array in the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-payment_dispute-getpaymentdispute" target="_blank ">getPaymentDispute</a> response. <br><br><span class="tablenote"><strong>Note:</strong> Both the <strong>itemId</strong> and <strong>lineItemID</strong> fields are needed to identify each order line item.</span>
    line_items: Optional[list[OrderLineItems]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateEvidencePaymentDisputeRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateEvidencePaymentDisputeRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateEvidencePaymentDisputeRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .evidence_type_enum import EvidenceTypeEnum
        from .file_evidence import FileEvidence
        from .order_line_items import OrderLineItems

        from .evidence_type_enum import EvidenceTypeEnum
        from .file_evidence import FileEvidence
        from .order_line_items import OrderLineItems

        fields: dict[str, Callable[[Any], None]] = {
            "evidenceId": lambda n : setattr(self, 'evidence_id', n.get_str_value()),
            "evidenceType": lambda n : setattr(self, 'evidence_type', n.get_enum_value(EvidenceTypeEnum)),
            "files": lambda n : setattr(self, 'files', n.get_collection_of_object_values(FileEvidence)),
            "lineItems": lambda n : setattr(self, 'line_items', n.get_collection_of_object_values(OrderLineItems)),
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
        writer.write_str_value("evidenceId", self.evidence_id)
        writer.write_enum_value("evidenceType", self.evidence_type)
        writer.write_collection_of_object_values("files", self.files)
        writer.write_collection_of_object_values("lineItems", self.line_items)
        writer.write_additional_data_value(self.additional_data)
    

