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
class ItemDetails(AdditionalDataHolder, Parsable):
    """
    This type provides information about the line item associated with the INR inquiry.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field indicates the item related to the inquiry is hidden (the respective content is not returned). This field is returned as 'true' if the item is on hold due to eBay policy violation; false otherwise.
    item_on_hold: Optional[bool] = None
    # This field provides an URL where the gallery picture of the item may be viewed. This field is returned when available. If the item is on hold, this field may not be returned.
    item_picture_url: Optional[str] = None
    # This type is used to expressed dollar amounts and the currency used.
    item_price: Optional[Amount] = None
    # The title of the eBay listing. If the item is on hold, the <b>itemID</b> of the listing is returned instead of the title.
    item_title: Optional[str] = None
    # When available, this field provides the URL to the item purchase page. If the item is on hold, a placeholder may be returned instead of the gallery picture.
    view_purchased_item_url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ItemDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ItemDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ItemDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "itemOnHold": lambda n : setattr(self, 'item_on_hold', n.get_bool_value()),
            "itemPictureUrl": lambda n : setattr(self, 'item_picture_url', n.get_str_value()),
            "itemPrice": lambda n : setattr(self, 'item_price', n.get_object_value(Amount)),
            "itemTitle": lambda n : setattr(self, 'item_title', n.get_str_value()),
            "viewPurchasedItemUrl": lambda n : setattr(self, 'view_purchased_item_url', n.get_str_value()),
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
        writer.write_bool_value("itemOnHold", self.item_on_hold)
        writer.write_str_value("itemPictureUrl", self.item_picture_url)
        writer.write_object_value("itemPrice", self.item_price)
        writer.write_str_value("itemTitle", self.item_title)
        writer.write_str_value("viewPurchasedItemUrl", self.view_purchased_item_url)
        writer.write_additional_data_value(self.additional_data)
    

