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
    from .address import Address

@dataclass
class ReturnAddressRequest(AdditionalDataHolder, Parsable):
    """
    This type is used by the request payload of the <b>POST /post-order/v2/casemanagement/{caseId}/provide_return_address</b> method, and the payload is used to provide the seller's return address and Return Merchandise Authorization (RMA) number (if applicable) to the seller.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The first name associated with the seller's return address, or if applicable, a business or store name.<br/><br/>If a first name or business/store name is defined for the return address, this field should be included in the <b>POST /post-order/v2/casemanagement/{caseId}/provide_return_address</b> request.
    first_name: Optional[str] = None
    # The last name associated with the seller's return address. <br/><br/>If a last name is defined for the return address, this field should be included in the <b>POST /post-order/v2/casemanagement/{caseId}/provide_return_address</b> request.
    last_name: Optional[str] = None
    # The Return Merchandise Authorization (RMA) number associated with the item to be returned. An RMA number is a unique identifier that is provided by a manufacturer and authorizes the return of an item. This field is conditionally required if there is an RMA number associated with the item, and if the buyer is requesting an RMA number.
    r_m_a: Optional[str] = None
    # This type is used to define an address. It is used by all containers in the Post-Order API that provide an address.
    return_address: Optional[Address] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReturnAddressRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReturnAddressRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReturnAddressRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .address import Address

        from .address import Address

        fields: dict[str, Callable[[Any], None]] = {
            "firstName": lambda n : setattr(self, 'first_name', n.get_str_value()),
            "lastName": lambda n : setattr(self, 'last_name', n.get_str_value()),
            "RMA": lambda n : setattr(self, 'r_m_a', n.get_str_value()),
            "returnAddress": lambda n : setattr(self, 'return_address', n.get_object_value(Address)),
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
        writer.write_str_value("firstName", self.first_name)
        writer.write_str_value("lastName", self.last_name)
        writer.write_str_value("RMA", self.r_m_a)
        writer.write_object_value("returnAddress", self.return_address)
        writer.write_additional_data_value(self.additional_data)
    

