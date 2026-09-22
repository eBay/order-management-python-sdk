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
    from .buyer_close_reason_enum import BuyerCloseReasonEnum
    from .text import Text

@dataclass
class BuyerCloseCaseRequest(AdditionalDataHolder, Parsable):
    """
    The base request type of the <b>POST /post-order/v2/casemanagement/close</b> method, which is used to close an INR or a Return case on behalf of the buyer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumeration type lists the possible reasons why a buyer may close an INR inquiry or a case.
    close_reason: Optional[BuyerCloseReasonEnum] = None
    # This type is used by all containers that consist of text that is input by the buyer or seller.
    comments: Optional[Text] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BuyerCloseCaseRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BuyerCloseCaseRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BuyerCloseCaseRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .buyer_close_reason_enum import BuyerCloseReasonEnum
        from .text import Text

        from .buyer_close_reason_enum import BuyerCloseReasonEnum
        from .text import Text

        fields: dict[str, Callable[[Any], None]] = {
            "closeReason": lambda n : setattr(self, 'close_reason', n.get_enum_value(BuyerCloseReasonEnum)),
            "comments": lambda n : setattr(self, 'comments', n.get_object_value(Text)),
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
        writer.write_enum_value("closeReason", self.close_reason)
        writer.write_object_value("comments", self.comments)
        writer.write_additional_data_value(self.additional_data)
    

