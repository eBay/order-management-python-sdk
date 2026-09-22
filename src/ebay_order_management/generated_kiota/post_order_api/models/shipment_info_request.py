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
    from .text import Text

@dataclass
class ShipmentInfoRequest(AdditionalDataHolder, Parsable):
    """
    Base request type for the <b>POST /post-order/v2/inquiry/{inquiryId}/provide_shipment_info</b> method, which is used to provide shipment information about an order line item that is on its way to the buyer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This boolean field should be included and set to <code>true</code> if shipment tracking information for the order line item is already available in the eBay system. If this field is included in the request and set to <code>true</code>, no other shipment tracking fields are necessary, although they can still be provided by the seller.
    proof_of_shipment_uploaded: Optional[bool] = None
    # This type is used by all containers that consist of text that is input by the buyer or seller.
    seller_comments: Optional[Text] = None
    # This field can be included and set to <code>true</code> if the shipping carrier used to ship the package uses tracking information. Most, but not all shipping carriers provide shipment tracking numbers.
    shipped_with_tracking: Optional[bool] = None
    # The seller provides the name of the shipping carrier in this field. This field is conditionally required unless shipment tracking information has already been uploaded to the eBay system (<b>proofOfShipmentUploaded</b>=<code>true</code>). A list of shipping carrier enumeration values can be found in the <a href="/devzone/post-order/types/ShippingCarrierEnum.html">ShippingCarrierEnum</a> type definition.
    shipping_carrier_name: Optional[str] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    shipping_date: Optional[DateTime] = None
    # The seller provides the shipping carrier's tracking number in this field. This field is conditionally required unless shipment tracking information has already been uploaded to the eBay system (<b>proofOfShipmentUploaded</b>=<code>true</code>).<br/><br/>The accuracy of this tracking number cannot be verified by eBay, so the seller should make sure that the number is accurate.
    tracking_number: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShipmentInfoRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShipmentInfoRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShipmentInfoRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .date_time import DateTime
        from .text import Text

        from .date_time import DateTime
        from .text import Text

        fields: dict[str, Callable[[Any], None]] = {
            "proofOfShipmentUploaded": lambda n : setattr(self, 'proof_of_shipment_uploaded', n.get_bool_value()),
            "sellerComments": lambda n : setattr(self, 'seller_comments', n.get_object_value(Text)),
            "shippedWithTracking": lambda n : setattr(self, 'shipped_with_tracking', n.get_bool_value()),
            "shippingCarrierName": lambda n : setattr(self, 'shipping_carrier_name', n.get_str_value()),
            "shippingDate": lambda n : setattr(self, 'shipping_date', n.get_object_value(DateTime)),
            "trackingNumber": lambda n : setattr(self, 'tracking_number', n.get_str_value()),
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
        writer.write_bool_value("proofOfShipmentUploaded", self.proof_of_shipment_uploaded)
        writer.write_object_value("sellerComments", self.seller_comments)
        writer.write_bool_value("shippedWithTracking", self.shipped_with_tracking)
        writer.write_str_value("shippingCarrierName", self.shipping_carrier_name)
        writer.write_object_value("shippingDate", self.shipping_date)
        writer.write_str_value("trackingNumber", self.tracking_number)
        writer.write_additional_data_value(self.additional_data)
    

