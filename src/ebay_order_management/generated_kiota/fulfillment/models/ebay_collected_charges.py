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
    from .charge import Charge

@dataclass
class EbayCollectedCharges(AdditionalDataHolder, Parsable):
    """
    This type contains the breakdown of costs that are collected by eBay from the buyer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array shows any charges that eBay collects from the buyer.<br><br><span class="tablenote"><strong> Note: </strong> Currently, the only supported charge type is <code>BUYER_PROTECTION</code>.</span>
    charges: Optional[list[Charge]] = None
    # This container consists of costs related to eBay Shipping collected by eBay from the buyer of this order.
    ebay_shipping: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EbayCollectedCharges:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EbayCollectedCharges
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return EbayCollectedCharges()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .charge import Charge

        from .amount import Amount
        from .charge import Charge

        fields: dict[str, Callable[[Any], None]] = {
            "charges": lambda n : setattr(self, 'charges', n.get_collection_of_object_values(Charge)),
            "ebayShipping": lambda n : setattr(self, 'ebay_shipping', n.get_object_value(Amount)),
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
        writer.write_collection_of_object_values("charges", self.charges)
        writer.write_object_value("ebayShipping", self.ebay_shipping)
        writer.write_additional_data_value(self.additional_data)
    

