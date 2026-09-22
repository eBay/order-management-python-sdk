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
    from .date_time import DateTime

@dataclass
class ResolutionEstimate(AdditionalDataHolder, Parsable):
    """
    This type defines the estimated resolution date for the inquiry.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    resolution_estimate_date: Optional[DateTime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ResolutionEstimate:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ResolutionEstimate
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ResolutionEstimate()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .date_time import DateTime

        from .date_time import DateTime

        fields: dict[str, Callable[[Any], None]] = {
            "resolutionEstimateDate": lambda n : setattr(self, 'resolution_estimate_date', n.get_object_value(DateTime)),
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
        writer.write_object_value("resolutionEstimateDate", self.resolution_estimate_date)
        writer.write_additional_data_value(self.additional_data)
    

