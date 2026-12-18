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
    from .amount import Amount

@dataclass
class AppliedPromotion(AdditionalDataHolder, Parsable):
    """
    This type contains information about an seller-created discount that is applied to a line item.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A description of the seller-created discount .
    description: Optional[str] = None
    # The monetary amount of the discount that the buyer will receive.
    discount_amount: Optional[Amount] = None
    # An eBay-generated unique identifier of the seller-created discount.<br><br> Multiple types of discounts are available to eBay sellers, including order size/volume discounts, shipping discounts, special coupons, and price markdowns. Discounts can be managed through the Marketing tab of Seller Hub in My eBay or by using the Marketing API's <strong>createItemPromotion</strong> method.
    promotion_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AppliedPromotion:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AppliedPromotion
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AppliedPromotion()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "discountAmount": lambda n : setattr(self, 'discount_amount', n.get_object_value(Amount)),
            "promotionId": lambda n : setattr(self, 'promotion_id', n.get_str_value()),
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
        writer.write_str_value("description", self.description)
        writer.write_object_value("discountAmount", self.discount_amount)
        writer.write_str_value("promotionId", self.promotion_id)
        writer.write_additional_data_value(self.additional_data)
    

