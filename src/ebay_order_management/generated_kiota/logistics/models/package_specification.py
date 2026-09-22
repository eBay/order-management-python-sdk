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
    from .dimensions import Dimensions
    from .weight import Weight

@dataclass
class PackageSpecification(AdditionalDataHolder, Parsable):
    """
    This complex type specifies the dimensions and weight of a package.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Declares the height, length, width, and unit of measure for the package to be shipped.
    dimensions: Optional[Dimensions] = None
    # Declares the weight of the package.
    weight: Optional[Weight] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PackageSpecification:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PackageSpecification
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PackageSpecification()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .dimensions import Dimensions
        from .weight import Weight

        from .dimensions import Dimensions
        from .weight import Weight

        fields: dict[str, Callable[[Any], None]] = {
            "dimensions": lambda n : setattr(self, 'dimensions', n.get_object_value(Dimensions)),
            "weight": lambda n : setattr(self, 'weight', n.get_object_value(Weight)),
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
        writer.write_object_value("dimensions", self.dimensions)
        writer.write_object_value("weight", self.weight)
        writer.write_additional_data_value(self.additional_data)
    

