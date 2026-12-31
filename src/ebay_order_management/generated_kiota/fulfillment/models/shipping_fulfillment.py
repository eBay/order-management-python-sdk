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
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .line_item_reference import LineItemReference

@dataclass
class ShippingFulfillment(AdditionalDataHolder, Parsable):
    """
    This type contains the complete details of an existing fulfillment for an order. An order can have multiple fulfillments; each one represents a separately created fulfillment/package.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the fulfillment. This eBay-generated value is created with a successful <strong>createShippingFulfillment</strong> or <strong>createAdditionalShippingFulfillment</strong> call. An order can have multiple fulfillment IDs, and each fulfillment ID represents a separately created fulfillment/package.
    fulfillment_id: Optional[str] = None
    # This array contains a list of one or more line items (and purchased quantity) to which the fulfillment applies.
    line_items: Optional[list[LineItemReference]] = None
    # The tracking number provided by the shipping carrier for the package shipped in this fulfillment. This field is returned if available.
    shipment_tracking_number: Optional[str] = None
    # The date and time that the fulfillment package was shipped. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. This field should only be returned if the package has been shipped.<br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    shipped_date: Optional[datetime.datetime] = None
    # The eBay code identifying the shipping carrier for this fulfillment. This field is returned if available. <br><br><span class="tablenote"><strong>Note:</strong> The Trading API's <strong>ShippingCarrierCodeType</strong> enumeration type contains the most current list of eBay shipping carrier codes and the countries served by each carrier. See <a href="https://developer.ebay.com/Devzone/XML/docs/Reference/eBay/types/ShippingCarrierCodeType.html " target="_blank">ShippingCarrierCodeType</a>.</span>
    shipping_carrier_code: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingFulfillment:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingFulfillment
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingFulfillment()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .line_item_reference import LineItemReference

        from .line_item_reference import LineItemReference

        fields: dict[str, Callable[[Any], None]] = {
            "fulfillmentId": lambda n : setattr(self, 'fulfillment_id', n.get_str_value()),
            "lineItems": lambda n : setattr(self, 'line_items', n.get_collection_of_object_values(LineItemReference)),
            "shipmentTrackingNumber": lambda n : setattr(self, 'shipment_tracking_number', n.get_str_value()),
            "shippedDate": lambda n : setattr(self, 'shipped_date', n.get_datetime_value()),
            "shippingCarrierCode": lambda n : setattr(self, 'shipping_carrier_code', n.get_str_value()),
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
        writer.write_str_value("fulfillmentId", self.fulfillment_id)
        writer.write_collection_of_object_values("lineItems", self.line_items)
        writer.write_str_value("shipmentTrackingNumber", self.shipment_tracking_number)
        writer.write_datetime_value("shippedDate", self.shipped_date)
        writer.write_str_value("shippingCarrierCode", self.shipping_carrier_code)
        writer.write_additional_data_value(self.additional_data)
    

