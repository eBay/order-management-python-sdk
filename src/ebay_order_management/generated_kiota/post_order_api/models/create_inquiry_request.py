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
    from .desired_outcome_type_enum import DesiredOutcomeTypeEnum
    from .text import Text

@dataclass
class CreateInquiryRequest(AdditionalDataHolder, Parsable):
    """
    The base request type of the <b>POST /post-order/v2/inquiry</b> method, which is used to create an Item Not Received (INR) inquiry on behalf of the buyer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This integer is the quantity of the line item purchased by the buyer. This value will usually be <code>1</code> unless the buyer purchased multiple quantity of a line item in a multiple-quantity, fixed-priced listing. <br/><br/>If this field is omitted, its value defaults to <code>1</code>.
    claim_quantity: Optional[int] = None
    # This type is used by all containers that consist of text that is input by the buyer or seller.
    comments: Optional[Text] = None
    # This enumerated type lists the desired outcomes that the buyer may specify when creating an INR inquiry.
    desired_outcome: Optional[DesiredOutcomeTypeEnum] = None
    # The unique identifier of the eBay listing where the line item was purchased. This field and the <b>transactionId</b> field are required in order to identify the line item for which an INR inquiry will be created.
    item_id: Optional[str] = None
    # The unique identifier for the purchase of a item. This value is created right when the buyer is committed to buying the item, whether that  buyer uses a 'Buy it Now' capability, is the winning bidder of an auction, or the buyer's Best Offer is accepted by the seller. This field and the <b>itemId</b> field are required in order to identify the line item for which an INR inquiry will be created.
    transaction_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateInquiryRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateInquiryRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateInquiryRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .desired_outcome_type_enum import DesiredOutcomeTypeEnum
        from .text import Text

        from .desired_outcome_type_enum import DesiredOutcomeTypeEnum
        from .text import Text

        fields: dict[str, Callable[[Any], None]] = {
            "claimQuantity": lambda n : setattr(self, 'claim_quantity', n.get_int_value()),
            "comments": lambda n : setattr(self, 'comments', n.get_object_value(Text)),
            "desiredOutcome": lambda n : setattr(self, 'desired_outcome', n.get_enum_value(DesiredOutcomeTypeEnum)),
            "itemId": lambda n : setattr(self, 'item_id', n.get_str_value()),
            "transactionId": lambda n : setattr(self, 'transaction_id', n.get_str_value()),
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
        writer.write_int_value("claimQuantity", self.claim_quantity)
        writer.write_object_value("comments", self.comments)
        writer.write_enum_value("desiredOutcome", self.desired_outcome)
        writer.write_str_value("itemId", self.item_id)
        writer.write_str_value("transactionId", self.transaction_id)
        writer.write_additional_data_value(self.additional_data)
    

