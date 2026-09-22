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

@dataclass
class LineItemProperties(AdditionalDataHolder, Parsable):
    """
    This type contains information about the eBay programs under which a line item was listed and sold.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A value of <code>true</code> indicates that the line item is covered by eBay's Buyer Protection program.
    buyer_protection: Optional[bool] = None
    # This field is only returned if <code>true</code> and indicates that the purchase occurred by the buyer and seller mutually agreeing on a Best Offer amount. The Best Offer feature can be set up for any listing type, but if this feature is set up for an auction listing, it will no longer be available once a bid has been placed on the listing.
    from_best_offer: Optional[bool] = None
    # This field is only returned if <code>true</code> and indicates that the line item was sold as a result of a seller's ad campaign.
    sold_via_ad_campaign: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LineItemProperties:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LineItemProperties
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LineItemProperties()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "buyerProtection": lambda n : setattr(self, 'buyer_protection', n.get_bool_value()),
            "fromBestOffer": lambda n : setattr(self, 'from_best_offer', n.get_bool_value()),
            "soldViaAdCampaign": lambda n : setattr(self, 'sold_via_ad_campaign', n.get_bool_value()),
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
        writer.write_bool_value("buyerProtection", self.buyer_protection)
        writer.write_bool_value("fromBestOffer", self.from_best_offer)
        writer.write_bool_value("soldViaAdCampaign", self.sold_via_ad_campaign)
        writer.write_additional_data_value(self.additional_data)
    

