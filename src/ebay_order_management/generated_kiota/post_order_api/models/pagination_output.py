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

@dataclass
class PaginationOutput(AdditionalDataHolder, Parsable):
    """
    This type contains information about the pagination of a  response payload. The entries (data records) returned by the request are grouped into <i>pages</i>, which are limited in size according to the number of entries per page as specified by the <b>limit</b> field.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The maximum number of entries to return per request. This value is set through the <b>limit</b> query parameter in the request (or the default value is used if this query parameter is omitted). <br/><br/>The value of the <b>totalEntries</b> field divided by the value of this field determines the value of the <b>totalPages</b> field. 
    limit: Optional[int] = None
    # The offset value indicates the number of entries to skip in the results set before returning the first entry in the paginated response. The <b>offset</b> query parameter is paired with the <b>limit</b> query parameter to control the number of entries returned in the response, and which entries appear on that page of data. For example, if you supply an <b>offset</b> of <code>0</code> and a <b>limit</b> of <code>10</code>, the first page of the response contains the first 10 entries from the results set. If the <b>offset</b> was set to <code>10</code> and the <b>limit</b> was set to <code>20</code>, the first page of the results set would contain entries 11-30. <br/><br/>The <b>offset</b> value defaults to <code>0</code> if the <b>offset</b> query parameter is omitted from the request.
    offset: Optional[int] = None
    # The total number of entries that match the current input criteria of the request. This value divided by the value of the <b>limit</b> field determines the value of the <b>totalPages</b> field.
    total_entries: Optional[int] = None
    # The total number of pages of entries that match the current input criteria of the request.  <br/><br/>This value is determined by dividing the value of the <b>totalEntries</b> field by the value of the <b>limit</b> field. If <b>totalPages</b> is more than <code>1</code>, subsequent calls must be used to view subsequent pages in the results set.
    total_pages: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaginationOutput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaginationOutput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaginationOutput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "limit": lambda n : setattr(self, 'limit', n.get_int_value()),
            "offset": lambda n : setattr(self, 'offset', n.get_int_value()),
            "totalEntries": lambda n : setattr(self, 'total_entries', n.get_int_value()),
            "totalPages": lambda n : setattr(self, 'total_pages', n.get_int_value()),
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
        writer.write_int_value("limit", self.limit)
        writer.write_int_value("offset", self.offset)
        writer.write_int_value("totalEntries", self.total_entries)
        writer.write_int_value("totalPages", self.total_pages)
        writer.write_additional_data_value(self.additional_data)
    

