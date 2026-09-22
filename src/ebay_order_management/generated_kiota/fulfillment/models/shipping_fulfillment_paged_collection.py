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
    from .error_detail_v3 import ErrorDetailV3
    from .shipping_fulfillment import ShippingFulfillment

@dataclass
class ShippingFulfillmentPagedCollection(AdditionalDataHolder, Parsable):
    """
    This type contains the specifications for the entire collection of shipping fulfillments that are associated with the order specified by a <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-getshippingfulfillments" target="_blank">getShippingFulfillments</a> call. The <strong>fulfillments</strong> container returns an array of all the fulfillments in the collection.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array contains one or more fulfillments required for the order that was specified in method endpoint.
    fulfillments: Optional[list[ShippingFulfillment]] = None
    # The total number of fulfillments in the specified order.<br><br><span class="tablenote"><strong>Note:</strong> If no fulfillments are found for the order, this field is returned with a value of <code>0</code>.</span>
    total: Optional[int] = None
    # This array is only returned if one or more errors or warnings occur with the call request.
    warnings: Optional[list[ErrorDetailV3]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingFulfillmentPagedCollection:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingFulfillmentPagedCollection
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingFulfillmentPagedCollection()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_detail_v3 import ErrorDetailV3
        from .shipping_fulfillment import ShippingFulfillment

        from .error_detail_v3 import ErrorDetailV3
        from .shipping_fulfillment import ShippingFulfillment

        fields: dict[str, Callable[[Any], None]] = {
            "fulfillments": lambda n : setattr(self, 'fulfillments', n.get_collection_of_object_values(ShippingFulfillment)),
            "total": lambda n : setattr(self, 'total', n.get_int_value()),
            "warnings": lambda n : setattr(self, 'warnings', n.get_collection_of_object_values(ErrorDetailV3)),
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
        writer.write_collection_of_object_values("fulfillments", self.fulfillments)
        writer.write_int_value("total", self.total)
        writer.write_collection_of_object_values("warnings", self.warnings)
        writer.write_additional_data_value(self.additional_data)
    

