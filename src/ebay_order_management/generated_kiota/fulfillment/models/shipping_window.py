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
    from .shipping_window_status_enum import ShippingWindowStatusEnum

@dataclass
class ShippingWindow(AdditionalDataHolder, Parsable):
    """
    This type contains the details of the combine-shipping window associated with an order line item.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The date and time when the shipping window ends. This timestamp is in ISO 8601 format, which uses the 24-hour UTC clock. This field is returned only when an end date is available for the shipping window.
    shipping_window_end_date: Optional[datetime.datetime] = None
    # This enumeration value indicates the current status of the combine-shipping window.
    status: Optional[ShippingWindowStatusEnum] = None
    # This field is used to specify the unique identifier of the combine-shipping group associated with the order line item.
    window_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingWindow:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingWindow
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingWindow()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .shipping_window_status_enum import ShippingWindowStatusEnum

        from .shipping_window_status_enum import ShippingWindowStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "shippingWindowEndDate": lambda n : setattr(self, 'shipping_window_end_date', n.get_datetime_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(ShippingWindowStatusEnum)),
            "windowId": lambda n : setattr(self, 'window_id', n.get_str_value()),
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
        writer.write_datetime_value("shippingWindowEndDate", self.shipping_window_end_date)
        writer.write_enum_value("status", self.status)
        writer.write_str_value("windowId", self.window_id)
        writer.write_additional_data_value(self.additional_data)
    

