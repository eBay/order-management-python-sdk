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
    from .contact import Contact
    from .order import Order
    from .package_specification import PackageSpecification

@dataclass
class ShippingQuoteRequest(AdditionalDataHolder, Parsable):
    """
    This complex type defines the request body for <strong>createShippingQuote</strong>. Sellers <i>request a quote</i> for a shipment by defining the "To" and "From" addresses for the package, plus the package's size.  <br><br>Carriers respond by offering up a "rate" for the service that best fits the seller's needs.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # In this array, the seller specifies one or more orders that will be shipped in the shipping package. <br><br>A shipping package can contain any number of line items from one or more orders, providing they all ship in the same package.  <br><br><strong>Maximum list size:</strong> 10
    orders: Optional[list[Order]] = None
    # Declares the weight and dimensions of the package.
    package_specification: Optional[PackageSpecification] = None
    # The address and contact details pertaining to the origin of the shipment.
    ship_from: Optional[Contact] = None
    # The address and contact details pertaining to the shipment's destination.
    ship_to: Optional[Contact] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingQuoteRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingQuoteRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingQuoteRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .contact import Contact
        from .order import Order
        from .package_specification import PackageSpecification

        from .contact import Contact
        from .order import Order
        from .package_specification import PackageSpecification

        fields: dict[str, Callable[[Any], None]] = {
            "orders": lambda n : setattr(self, 'orders', n.get_collection_of_object_values(Order)),
            "packageSpecification": lambda n : setattr(self, 'package_specification', n.get_object_value(PackageSpecification)),
            "shipFrom": lambda n : setattr(self, 'ship_from', n.get_object_value(Contact)),
            "shipTo": lambda n : setattr(self, 'ship_to', n.get_object_value(Contact)),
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
        writer.write_collection_of_object_values("orders", self.orders)
        writer.write_object_value("packageSpecification", self.package_specification)
        writer.write_object_value("shipFrom", self.ship_from)
        writer.write_object_value("shipTo", self.ship_to)
        writer.write_additional_data_value(self.additional_data)
    

