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
    from .length_unit_of_measure_enum import LengthUnitOfMeasureEnum

@dataclass
class Dimensions(AdditionalDataHolder, Parsable):
    """
    This complex type defines the dimensions of a package to be shipped.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The numeric value of the height of the package.
    height: Optional[str] = None
    # The numeric value of the length of the package.
    length: Optional[str] = None
    # The unit of measure used to express the height, length, and width of the package.
    unit: Optional[LengthUnitOfMeasureEnum] = None
    # The numeric value of the width of the package.
    width: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Dimensions:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Dimensions
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Dimensions()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .length_unit_of_measure_enum import LengthUnitOfMeasureEnum

        from .length_unit_of_measure_enum import LengthUnitOfMeasureEnum

        fields: dict[str, Callable[[Any], None]] = {
            "height": lambda n : setattr(self, 'height', n.get_str_value()),
            "length": lambda n : setattr(self, 'length', n.get_str_value()),
            "unit": lambda n : setattr(self, 'unit', n.get_enum_value(LengthUnitOfMeasureEnum)),
            "width": lambda n : setattr(self, 'width', n.get_str_value()),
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
        writer.write_str_value("height", self.height)
        writer.write_str_value("length", self.length)
        writer.write_enum_value("unit", self.unit)
        writer.write_str_value("width", self.width)
        writer.write_additional_data_value(self.additional_data)
    

