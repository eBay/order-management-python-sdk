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
    from .phone_number import PhoneNumber

@dataclass
class ExtendedContact(AdditionalDataHolder, Parsable):
    """
    This type contains shipping and contact information for a buyer or an eBay shipping partner.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The company name associated with the buyer or eBay shipping partner. This field is only returned if defined/applicable to the buyer or eBay shipping partner.
    company_name: Optional[str] = None
    # This container shows the shipping address of the buyer or eBay shipping partner.
    contact_address: Optional[Address] = None
    # This field contains the email address of the buyer. This address will be returned for up to 14 days from order creation. If an order is more than 14 days old, no address is returned.<br><br><span class="tablenote"> <strong>Note:</strong> If returned, this field contains the email address of the buyer, even for Global Shipping Program shipments.<br><br>The <strong>email</strong> will not be returned for any order that is more than 90 days old.</span>
    email: Optional[str] = None
    # The full name of the buyer or eBay shipping partner.<br><br><span class="tablenote"><strong>Note:</strong> The <strong>fullName</strong> will not be returned for any order that is more than 90 days old.</span>
    full_name: Optional[str] = None
    # The primary telephone number of the buyer or eBay shipping partner.<br><br><span class="tablenote"><strong>Note:</strong> The <strong>primaryPhone</strong> will not be returned for any order that is more than 90 days old.</span>
    primary_phone: Optional[PhoneNumber] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ExtendedContact:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ExtendedContact
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ExtendedContact()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .address import Address
        from .phone_number import PhoneNumber

        from .address import Address
        from .phone_number import PhoneNumber

        fields: dict[str, Callable[[Any], None]] = {
            "companyName": lambda n : setattr(self, 'company_name', n.get_str_value()),
            "contactAddress": lambda n : setattr(self, 'contact_address', n.get_object_value(Address)),
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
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
        writer.write_str_value("email", self.email)
        writer.write_str_value("fullName", self.full_name)
        writer.write_object_value("primaryPhone", self.primary_phone)
        writer.write_additional_data_value(self.additional_data)
    

