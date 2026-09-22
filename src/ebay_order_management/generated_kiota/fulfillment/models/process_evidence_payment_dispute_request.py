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
class ProcessEvidencePaymentDisputeRequest(AdditionalDataHolder, Parsable):
    """
    The vase type for evidence processing requests.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumeration type defines the different types of evidential documentation. | - **PROOF_OF_DELIVERY**: <strong>Important!</strong> This enum value is currently not supported for adding shipment tracking information for proof of delivery. Instead, use the createShippingFulfillment method to provide shipment tracking information evidence for a dispute.<br>This enumeration value indicates that the evidential documentation is for proof of order delivery. An example is shipment tracking information from a shipping carrier. A PROOF_OF_DELIVERY document might be needed if the buyer initiated the payment dispute for not receiving the item. - **PROOF_OF_AUTHENTICITY**: This enumeration value indicates that the evidential documentation is for proof of item authenticity. A PROOF_OF_AUTHENTICITY document/image might be needed if the buyer initiated the payment dispute due to suspecting that the item may be counterfeit. - **PROOF_OF_ITEM_AS_DESCRIBED**: This enumeration value indicates that the evidential documentation is to show that the item is as described. This document may be a photo. A PROOF_OF_ITEM_AS_DESCRIBED document might be needed if the buyer initiated the payment dispute because they thought the item was not as subscribed. - **PROOF_OF_CREDIT_NOT_DUE**: This enumeration value indicates that the evidential documentation is for proof of credit not due. A PROOF_OF_CREDIT_NOT_DUE document/image might be needed if the buyer initiated the payment dispute due to expecting a credit. - **PROOF_OF_RETURN_NOT_RECEIVED**: This enumeration value indicates that the evidential documentation is for proof that a return item has not been received by the seller, so a refund has not yet been issued. - **PROOF_OF_DELIVERY_AS_FILE**: This enumeration value indicates that the evidential documentation is a file that is proof of order delivery. - **PROOF_OF_DELIVERY_SIGNATURE**: This enumeration value indicates that the evidential documentation is a delivery signature file. - **PROOF_OF_PICKUP**: This enumeration value indicates that the evidential documentation is for buy online, pick up in store. - **OPTIONAL_SUPPORTING_DOCUMENTS**: This enumeration value indicates that the evidential documentation is optional.
    evidence_type: Optional[EvidenceTypeEnum] = None
    # This array is used to specify one or more evidence files that will be added to or update the evidence set associated with a payment dispute.
    files: Optional[list[FileEvidence]] = None
    # This array identifies the order line item(s) for which the evidence file(s) will be applicable. These values are returned under the evidenceRequests.lineItems array in the getPaymentDispute response.
    line_items: Optional[list[OrderLineItems]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ProcessEvidencePaymentDisputeRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ProcessEvidencePaymentDisputeRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ProcessEvidencePaymentDisputeRequest()
    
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
        writer.write_enum_value("evidenceType", self.evidence_type)
        writer.write_collection_of_object_values("files", self.files)
        writer.write_collection_of_object_values("lineItems", self.line_items)
        writer.write_additional_data_value(self.additional_data)
    

