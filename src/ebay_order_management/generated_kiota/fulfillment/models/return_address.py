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
    from .country_code_enum import CountryCodeEnum
    from .phone import Phone

@dataclass
class ReturnAddress(AdditionalDataHolder, Parsable):
    """
    This type is used by the payment dispute methods, and is relevant if the buyer will be returning the item to the seller.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The first line of the street address.
    address_line1: Optional[str] = None
    # The second line of the street address. This line is not always necessary, but is often used for apartment number or suite number, or other relevant information that can not fit on the first line.
    address_line2: Optional[str] = None
    # The city of the return address.
    city: Optional[str] = None
    # The country's two-letter, ISO 3166-1 country code. See the enumeration type for a country's value.
    country: Optional[CountryCodeEnum] = None
    # The county of the return address. Counties are not applicable to all countries.
    county: Optional[str] = None
    # The full name of the return address owner.
    full_name: Optional[str] = None
    # The postal code of the return address.
    postal_code: Optional[str] = None
    # This container shows the seller's primary phone number associated with the return address.
    primary_phone: Optional[Phone] = None
    # The state or province of the return address.
    state_or_province: Optional[str] = None
    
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
        from .country_code_enum import CountryCodeEnum
        from .phone import Phone

        from .country_code_enum import CountryCodeEnum
        from .phone import Phone

        fields: dict[str, Callable[[Any], None]] = {
            "addressLine1": lambda n : setattr(self, 'address_line1', n.get_str_value()),
            "addressLine2": lambda n : setattr(self, 'address_line2', n.get_str_value()),
            "city": lambda n : setattr(self, 'city', n.get_str_value()),
            "country": lambda n : setattr(self, 'country', n.get_enum_value(CountryCodeEnum)),
            "county": lambda n : setattr(self, 'county', n.get_str_value()),
            "fullName": lambda n : setattr(self, 'full_name', n.get_str_value()),
            "postalCode": lambda n : setattr(self, 'postal_code', n.get_str_value()),
            "primaryPhone": lambda n : setattr(self, 'primary_phone', n.get_object_value(Phone)),
            "stateOrProvince": lambda n : setattr(self, 'state_or_province', n.get_str_value()),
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
        writer.write_str_value("addressLine1", self.address_line1)
        writer.write_str_value("addressLine2", self.address_line2)
        writer.write_str_value("city", self.city)
        writer.write_enum_value("country", self.country)
        writer.write_str_value("county", self.county)
        writer.write_str_value("fullName", self.full_name)
        writer.write_str_value("postalCode", self.postal_code)
        writer.write_object_value("primaryPhone", self.primary_phone)
        writer.write_str_value("stateOrProvince", self.state_or_province)
        writer.write_additional_data_value(self.additional_data)
    

