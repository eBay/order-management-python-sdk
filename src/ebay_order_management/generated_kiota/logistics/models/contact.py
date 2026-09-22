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
    from .contact_address import ContactAddress
    from .phone_number import PhoneNumber

@dataclass
class Contact(AdditionalDataHolder, Parsable):
    """
    This complex type contains contact information for an individual buyer or seller.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The company name with which the contact is associated.
    company_name: Optional[str] = None
    # The details of the contact's geographical address.
    contact_address: Optional[ContactAddress] = None
    # The contact's full name.
    full_name: Optional[str] = None
    # The contact's primary telephone number.
    primary_phone: Optional[PhoneNumber] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Contact:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Contact
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Contact()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .contact_address import ContactAddress
        from .phone_number import PhoneNumber

        from .contact_address import ContactAddress
        from .phone_number import PhoneNumber

        fields: dict[str, Callable[[Any], None]] = {
            "companyName": lambda n : setattr(self, 'company_name', n.get_str_value()),
            "contactAddress": lambda n : setattr(self, 'contact_address', n.get_object_value(ContactAddress)),
            "fullName": lambda n : setattr(self, 'full_name', n.get_str_value()),
            "primaryPhone": lambda n : setattr(self, 'primary_phone', n.get_object_value(PhoneNumber)),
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
        writer.write_str_value("companyName", self.company_name)
        writer.write_object_value("contactAddress", self.contact_address)
        writer.write_str_value("fullName", self.full_name)
        writer.write_object_value("primaryPhone", self.primary_phone)
        writer.write_additional_data_value(self.additional_data)
    

