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
    from .error_detail_v3 import ErrorDetailV3
    from .order import Order
    from .package_specification import PackageSpecification
    from .rate import Rate

@dataclass
class ShippingQuote(AdditionalDataHolder, Parsable):
    """
    This complex type describes a "shipping quote," which contains the parameters for a package shipment. The shipping quote contains a list of "live quotes" or <i>rates</i> for the shipment. Rates are offered by a carrier for a particular service, or set of services, for shipping the package. Included in the shipping quote are the package specifications, the shipment's origin and destination addresses, and the shipping parameters specified by the seller.  <br><br>Use the <strong>rateId</strong> value to select the specific service you want when you create a shipment by calling <strong>createFromShippingQuote</strong>.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The date and time this quote was created, expressed as an ISO 8601 UTC string.
    creation_date: Optional[str] = None
    # The last date and time that this quote will be honored, expressed as an ISO 8601 UTC string. After this time the quote expires and the expressed rates can no longer be purchased.
    expiration_date: Optional[str] = None
    # A list of one or more orders that will be shipped in the shipping package.
    orders: Optional[list[Order]] = None
    # The weight and dimensions of the package covered by this shipping quote.
    package_specification: Optional[PackageSpecification] = None
    # A list of <i>rates</i> where each rate, as identified by a <strong>rateId</strong>, contains information about a specific shipping service offered by a carrier.  Rates include shipping carrier and service, the to and from locations, the pickup and delivery windows, the seller's shipping parameters, the service constraints, and the cost for the base service and a list of additional shipping options.<br><br><span class="tablenote"><strong>Note:</strong> The Logistics API only supports USPS shipping rates and labels.</span><br>Each rate offered is supported by a label service where you can purchase the rate, and associated shipping label, via a call to <strong>createFromShippingQuote</strong>.
    rates: Optional[list[Rate]] = None
    # The address and contact details for the origin of the shipment.
    ship_from: Optional[Contact] = None
    # The address and contact details for the destination of the shipment.
    ship_to: Optional[Contact] = None
    # The unique eBay-assigned ID for this shipping quote. The value of this field is associated with a specific package, based on its origin, destination, and size.
    shipping_quote_id: Optional[str] = None
    # A list of any warnings triggered by the request.
    warnings: Optional[list[ErrorDetailV3]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingQuote:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingQuote
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingQuote()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .contact import Contact
        from .error_detail_v3 import ErrorDetailV3
        from .order import Order
        from .package_specification import PackageSpecification
        from .rate import Rate

        from .contact import Contact
        from .error_detail_v3 import ErrorDetailV3
        from .order import Order
        from .package_specification import PackageSpecification
        from .rate import Rate

        fields: dict[str, Callable[[Any], None]] = {
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_str_value()),
            "expirationDate": lambda n : setattr(self, 'expiration_date', n.get_str_value()),
            "orders": lambda n : setattr(self, 'orders', n.get_collection_of_object_values(Order)),
            "packageSpecification": lambda n : setattr(self, 'package_specification', n.get_object_value(PackageSpecification)),
            "rates": lambda n : setattr(self, 'rates', n.get_collection_of_object_values(Rate)),
            "shipFrom": lambda n : setattr(self, 'ship_from', n.get_object_value(Contact)),
            "shipTo": lambda n : setattr(self, 'ship_to', n.get_object_value(Contact)),
            "shippingQuoteId": lambda n : setattr(self, 'shipping_quote_id', n.get_str_value()),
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
        writer.write_str_value("creationDate", self.creation_date)
        writer.write_str_value("expirationDate", self.expiration_date)
        writer.write_collection_of_object_values("orders", self.orders)
        writer.write_object_value("packageSpecification", self.package_specification)
        writer.write_collection_of_object_values("rates", self.rates)
        writer.write_object_value("shipFrom", self.ship_from)
        writer.write_object_value("shipTo", self.ship_to)
        writer.write_str_value("shippingQuoteId", self.shipping_quote_id)
        writer.write_collection_of_object_values("warnings", self.warnings)
        writer.write_additional_data_value(self.additional_data)
    

