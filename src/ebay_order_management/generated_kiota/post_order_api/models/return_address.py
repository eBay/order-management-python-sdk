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
class ReturnAddress(AdditionalDataHolder, Parsable):
    """
    This type provides the seller's return address and the Return Merchandise Authorization (RMA) number associated with the item (if applicable).
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This type is used to define an address. It is used by all containers in the Post-Order API that provide an address.
    address: Optional[Address] = None
    # This boolean field indicates whether or not the seller's return address (shown in the <b>address</b> container) can be modified. A value of <code>true</code> indicates that the return address can be modified, and a value of <code>false</code> indicates that the return address cannot be modified.
    editable: Optional[bool] = None
    # The first name associated with the return address, or if applicable, a business or store name.
    first_name: Optional[str] = None
    # The last name associated with the return address. This field will only be returned if applicable.
    last_name: Optional[str] = None
    # The Return Merchandise Authorization (RMA) identifier authorizing this return. This field is only returned if an RMA number exists for the order line item.
    r_m_a: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReturnAddress:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReturnAddress
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReturnAddress()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .address import Address

        from .address import Address

        fields: dict[str, Callable[[Any], None]] = {
            "address": lambda n : setattr(self, 'address', n.get_object_value(Address)),
            "editable": lambda n : setattr(self, 'editable', n.get_bool_value()),
            "firstName": lambda n : setattr(self, 'first_name', n.get_str_value()),
            "lastName": lambda n : setattr(self, 'last_name', n.get_str_value()),
            "RMA": lambda n : setattr(self, 'r_m_a', n.get_str_value()),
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
        writer.write_object_value("address", self.address)
        writer.write_bool_value("editable", self.editable)
        writer.write_str_value("firstName", self.first_name)
        writer.write_str_value("lastName", self.last_name)
        writer.write_str_value("RMA", self.r_m_a)
        writer.write_additional_data_value(self.additional_data)
    

