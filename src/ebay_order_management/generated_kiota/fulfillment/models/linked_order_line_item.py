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
    from .name_value_pair import NameValuePair
    from .tracking_info import TrackingInfo

@dataclass
class LinkedOrderLineItem(AdditionalDataHolder, Parsable):
    """
    This type contains data on a line item that is related to, but not a part of, the order.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array contains the complete set of item aspects for the linked line item. For example:<br><pre>"lineItemAspects": [<br>    {<br>        "name": "Tire Type",<br>        "value": "All Season"<br>    },<br><br>    ...<br> <br>    {<br>        "name": "Car Type",<br>        "value": "Performance"<br>    }<br>]</pre><span class="tablenote"><strong>Note:</strong> All item specifics for the line item are returned. The name/value pairs returned are in the language of the linked line item's listing site, which may vary from the seller's language.</span>
    line_item_aspects: Optional[list[NameValuePair]] = None
    # The unique identifier of the linked order line item.
    line_item_id: Optional[str] = None
    # The end of the date range in which the linked line item is expected to be delivered to the shipping address.
    max_estimated_delivery_date: Optional[datetime.datetime] = None
    # The beginning of the date range in which the linked line item is expected to be delivered to the shipping address.
    min_estimated_delivery_date: Optional[datetime.datetime] = None
    # The unique identifier of the order to which the linked line item belongs.
    order_id: Optional[str] = None
    # The eBay user ID of the seller who sold the linked line item. For example, the user ID of the tire seller.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>. </span>
    seller_id: Optional[str] = None
    # An array containing any shipment tracking information available for the linked line item.
    shipments: Optional[list[TrackingInfo]] = None
    # The listing title of the linked line item.<br><br><span class="tablenote"><strong>Note:</strong> The Item ID value for the listing will be returned in this field instead of the actual title if this particular listing is on-hold due to an eBay policy violation.</span>
    title: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LinkedOrderLineItem:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LinkedOrderLineItem
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LinkedOrderLineItem()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .name_value_pair import NameValuePair
        from .tracking_info import TrackingInfo

        from .name_value_pair import NameValuePair
        from .tracking_info import TrackingInfo

        fields: dict[str, Callable[[Any], None]] = {
            "lineItemAspects": lambda n : setattr(self, 'line_item_aspects', n.get_collection_of_object_values(NameValuePair)),
            "lineItemId": lambda n : setattr(self, 'line_item_id', n.get_str_value()),
            "maxEstimatedDeliveryDate": lambda n : setattr(self, 'max_estimated_delivery_date', n.get_datetime_value()),
            "minEstimatedDeliveryDate": lambda n : setattr(self, 'min_estimated_delivery_date', n.get_datetime_value()),
            "orderId": lambda n : setattr(self, 'order_id', n.get_str_value()),
            "sellerId": lambda n : setattr(self, 'seller_id', n.get_str_value()),
            "shipments": lambda n : setattr(self, 'shipments', n.get_collection_of_object_values(TrackingInfo)),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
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
        writer.write_collection_of_object_values("lineItemAspects", self.line_item_aspects)
        writer.write_str_value("lineItemId", self.line_item_id)
        writer.write_datetime_value("maxEstimatedDeliveryDate", self.max_estimated_delivery_date)
        writer.write_datetime_value("minEstimatedDeliveryDate", self.min_estimated_delivery_date)
        writer.write_str_value("orderId", self.order_id)
        writer.write_str_value("sellerId", self.seller_id)
        writer.write_collection_of_object_values("shipments", self.shipments)
        writer.write_str_value("title", self.title)
        writer.write_additional_data_value(self.additional_data)
    

