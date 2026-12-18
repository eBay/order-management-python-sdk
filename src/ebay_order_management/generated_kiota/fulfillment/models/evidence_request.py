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
    from .order_line_items import OrderLineItems

@dataclass
class EvidenceRequest(AdditionalDataHolder, Parsable):
    """
    This type is used by the <strong>evidenceRequests</strong> array that is returned in the <strong>getPaymentDispute</strong> response if one or more evidential files are being requested from the seller to help resolve the payment dispute.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the evidential file set. This field is only returned if an evidential file set exists for the payment dispute, and now an additional evidence file is being requested to be added to that same evidential file set.
    evidence_id: Optional[str] = None
    # This enumeration value shows the type of evidential document that is being requested from the seller.
    evidence_type: Optional[EvidenceTypeEnum] = None
    # This array shows one or more order line items for which the requested evidence file is needed.
    line_items: Optional[list[OrderLineItems]] = None
    # The timestamp in this field shows the date/time when eBay requested the evidential file from the seller in response to a payment dispute. <br><br>The timestamps returned here use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu. The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
    request_date: Optional[str] = None
    # The timestamp in this field shows the date/time when the seller is expected to provide the requested evidential file to eBay.  <br><br>The timestamps returned here use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu. The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
    respond_by_date: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EvidenceRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EvidenceRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return EvidenceRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .evidence_type_enum import EvidenceTypeEnum
        from .order_line_items import OrderLineItems

        from .evidence_type_enum import EvidenceTypeEnum
        from .order_line_items import OrderLineItems

        fields: dict[str, Callable[[Any], None]] = {
            "evidenceId": lambda n : setattr(self, 'evidence_id', n.get_str_value()),
            "evidenceType": lambda n : setattr(self, 'evidence_type', n.get_enum_value(EvidenceTypeEnum)),
            "lineItems": lambda n : setattr(self, 'line_items', n.get_collection_of_object_values(OrderLineItems)),
            "requestDate": lambda n : setattr(self, 'request_date', n.get_str_value()),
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
        writer.write_str_value("evidenceId", self.evidence_id)
        writer.write_enum_value("evidenceType", self.evidence_type)
        writer.write_collection_of_object_values("lineItems", self.line_items)
        writer.write_str_value("requestDate", self.request_date)
        writer.write_str_value("respondByDate", self.respond_by_date)
        writer.write_additional_data_value(self.additional_data)
    

