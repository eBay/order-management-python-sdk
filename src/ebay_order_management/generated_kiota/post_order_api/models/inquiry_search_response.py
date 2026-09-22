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
    from .inquiry_summary_type import InquirySummaryType
    from .pagination_output import PaginationOutput

@dataclass
class InquirySearchResponse(AdditionalDataHolder, Parsable):
    """
    The base response type of the <b>GET /post-order/v2/inquiry/search</b> method, which is used to retrieve INR inquiries based on filter criteria in the request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An array of one or more INR inquiries that match the filter criteria in request.
    members: Optional[list[InquirySummaryType]] = None
    # This type contains information about the pagination of a  response payload. The entries (data records) returned by the request are grouped into <i>pages</i>, which are limited in size according to the number of entries per page as specified by the <b>limit</b> field.
    pagination_output: Optional[PaginationOutput] = None
    # This integer value indicates the total number of INR inquiries that were found based on the input filter(s) in the request.
    total_number_of_inquiries: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InquirySearchResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InquirySearchResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InquirySearchResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .inquiry_summary_type import InquirySummaryType
        from .pagination_output import PaginationOutput

        from .inquiry_summary_type import InquirySummaryType
        from .pagination_output import PaginationOutput

        fields: dict[str, Callable[[Any], None]] = {
            "members": lambda n : setattr(self, 'members', n.get_collection_of_object_values(InquirySummaryType)),
            "paginationOutput": lambda n : setattr(self, 'pagination_output', n.get_object_value(PaginationOutput)),
            "totalNumberOfInquiries": lambda n : setattr(self, 'total_number_of_inquiries', n.get_int_value()),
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
        writer.write_collection_of_object_values("members", self.members)
        writer.write_object_value("paginationOutput", self.pagination_output)
        writer.write_int_value("totalNumberOfInquiries", self.total_number_of_inquiries)
        writer.write_additional_data_value(self.additional_data)
    

