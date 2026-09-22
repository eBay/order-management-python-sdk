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
    from .purchased_rate import PurchasedRate
    from .shipment_cancellation import ShipmentCancellation

@dataclass
class Shipment(AdditionalDataHolder, Parsable):
    """
    This complex type defines a shipment for a specific package (for example, a box or letter). Shipments are always linked to a purchased shipping label. 
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Cancellation status for the package, if one exists.
    cancellation: Optional[ShipmentCancellation] = None
    # The date and time the shipment was created, formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org" target="_blank">ISO 8601</a> string, which is based on the 24-hour Coordinated Universal Time (UTC) clock.  <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2018-08-20T07:09:00.000Z</code>
    creation_date: Optional[str] = None
    # If supported by the selected shipping carrier, this field can contain optional seller text to be printed on the shipping label.
    label_custom_message: Optional[str] = None
    # The direct URL the seller can use to download an image of the shipping label. By default, the file format is PDF. See <a href="/api-docs/sell/logistics/resources/shipment/methods/downloadLabelFile">downloadLabelFile</a> for requesting different response file formats.
    label_download_url: Optional[str] = None
    # The seller's desired label size. The support for multi-sized labels is shipping-carrier specific and if the size requested in the <strong>createFromShippingQuote</strong> call matches a size the carrier supports, the value will be represented here in the shipment. <br><br>Currently, the only valid value is: <code>4"x6"</code>
    label_size: Optional[str] = None
    # A list of one or more orders that will be shipped in the shipping package.
    orders: Optional[list[Order]] = None
    # The weight and dimensions of the package.
    package_specification: Optional[PackageSpecification] = None
    # The shipping rate that the seller has chosen to purchase for this shipment. Each rate, identified by a <strong>rateId</strong>, contains the offered base service, options, and shipping parameters that were selected for the package shipment.
    rate: Optional[PurchasedRate] = None
    # The address and contact details that should be used for item returns. Sellers have the option to define a return address that is different from their <strong>shipFrom</strong> address. If not specified, the return address defaults to the <strong>shipFrom</strong> address in the shipping quote.
    return_to: Optional[Contact] = None
    # The address and contact details for the origin of the package shipment.
    ship_from: Optional[Contact] = None
    # The address and contact details for the destination of the shipment.
    ship_to: Optional[Contact] = None
    # The unique eBay-assigned ID for the shipment. The ID is generated when the shipment is created by a call to <strong>createFromShippingQuote</strong>.
    shipment_id: Optional[str] = None
    # A unique carrier-assigned ID string that can be used to track the shipment.
    shipment_tracking_number: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Shipment:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Shipment
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Shipment()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .contact import Contact
        from .order import Order
        from .package_specification import PackageSpecification
        from .purchased_rate import PurchasedRate
        from .shipment_cancellation import ShipmentCancellation

        from .contact import Contact
        from .order import Order
        from .package_specification import PackageSpecification
        from .purchased_rate import PurchasedRate
        from .shipment_cancellation import ShipmentCancellation

        fields: dict[str, Callable[[Any], None]] = {
            "cancellation": lambda n : setattr(self, 'cancellation', n.get_object_value(ShipmentCancellation)),
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_str_value()),
            "labelCustomMessage": lambda n : setattr(self, 'label_custom_message', n.get_str_value()),
            "labelDownloadUrl": lambda n : setattr(self, 'label_download_url', n.get_str_value()),
            "labelSize": lambda n : setattr(self, 'label_size', n.get_str_value()),
            "orders": lambda n : setattr(self, 'orders', n.get_collection_of_object_values(Order)),
            "packageSpecification": lambda n : setattr(self, 'package_specification', n.get_object_value(PackageSpecification)),
            "rate": lambda n : setattr(self, 'rate', n.get_object_value(PurchasedRate)),
            "returnTo": lambda n : setattr(self, 'return_to', n.get_object_value(Contact)),
            "shipFrom": lambda n : setattr(self, 'ship_from', n.get_object_value(Contact)),
            "shipTo": lambda n : setattr(self, 'ship_to', n.get_object_value(Contact)),
            "shipmentId": lambda n : setattr(self, 'shipment_id', n.get_str_value()),
            "shipmentTrackingNumber": lambda n : setattr(self, 'shipment_tracking_number', n.get_str_value()),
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
        writer.write_object_value("cancellation", self.cancellation)
        writer.write_str_value("creationDate", self.creation_date)
        writer.write_str_value("labelCustomMessage", self.label_custom_message)
        writer.write_str_value("labelDownloadUrl", self.label_download_url)
        writer.write_str_value("labelSize", self.label_size)
        writer.write_collection_of_object_values("orders", self.orders)
        writer.write_object_value("packageSpecification", self.package_specification)
        writer.write_object_value("rate", self.rate)
        writer.write_object_value("returnTo", self.return_to)
        writer.write_object_value("shipFrom", self.ship_from)
        writer.write_object_value("shipTo", self.ship_to)
        writer.write_str_value("shipmentId", self.shipment_id)
        writer.write_str_value("shipmentTrackingNumber", self.shipment_tracking_number)
        writer.write_additional_data_value(self.additional_data)
    

