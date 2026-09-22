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
    from .funding_method_brand_enum import FundingMethodBrandEnum
    from .funding_method_type_enum import FundingMethodTypeEnum

@dataclass
class FundingSource(AdditionalDataHolder, Parsable):
    """
    This type shows the seller's funding source used for the buyer refund, or in the case where eBay issued the refund to the buyer, the seller's funding source used by eBay to recoup this refund money from the seller.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumeration type lists the possible credit card brands that can be used by eBay to fund a seller's refund to a buyer. This type is only applicable if a buyer refund will be funded using a seller's credit card as the funding source.
    brand: Optional[FundingMethodBrandEnum] = None
    # This provides a note about the funding source. This field is only returned if available, or it might get returned as an empty string.
    memo: Optional[str] = None
    # This enumeration type lists the possible funding methods that can be used by eBay to fund a seller's refund to a buyer.
    type: Optional[FundingMethodTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> FundingSource:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: FundingSource
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return FundingSource()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .funding_method_brand_enum import FundingMethodBrandEnum
        from .funding_method_type_enum import FundingMethodTypeEnum

        from .funding_method_brand_enum import FundingMethodBrandEnum
        from .funding_method_type_enum import FundingMethodTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "brand": lambda n : setattr(self, 'brand', n.get_enum_value(FundingMethodBrandEnum)),
            "memo": lambda n : setattr(self, 'memo', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(FundingMethodTypeEnum)),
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
        writer.write_enum_value("brand", self.brand)
        writer.write_str_value("memo", self.memo)
        writer.write_enum_value("type", self.type)
        writer.write_additional_data_value(self.additional_data)
    

