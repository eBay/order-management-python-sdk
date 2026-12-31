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

@dataclass
class ContactAddress(AdditionalDataHolder, Parsable):
    """
    This complex type specifies the details of a geographical address.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The first line of the street address.
    address_line1: Optional[str] = None
    # The second line of the street address. Use this field for additional address information, such as a suite or apartment number.
    address_line2: Optional[str] = None
    # The city in which the address is located.
    city: Optional[str] = None
    # The country of the address, represented as a two-letter <a href="https://www.iso.org/iso-3166-country-codes.html" title="https://www.iso.org" target="_blank">ISO 3166</a> country code. For example, <code>US</code> represents the United States and <code>DE</code> represents Germany.
    country_code: Optional[CountryCodeEnum] = None
    # The county (not country) in which the address is located. Counties typically contain multiple cities or towns.
    county: Optional[str] = None
    # The postal code of the address.
    postal_code: Optional[str] = None
    # The state or province in which the address is located. States and provinces often contain multiple counties.
    state_or_province: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ContactAddress:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ContactAddress
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ContactAddress()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .country_code_enum import CountryCodeEnum

        from .country_code_enum import CountryCodeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "addressLine1": lambda n : setattr(self, 'address_line1', n.get_str_value()),
            "addressLine2": lambda n : setattr(self, 'address_line2', n.get_str_value()),
            "city": lambda n : setattr(self, 'city', n.get_str_value()),
            "countryCode": lambda n : setattr(self, 'country_code', n.get_enum_value(CountryCodeEnum)),
            "county": lambda n : setattr(self, 'county', n.get_str_value()),
            "postalCode": lambda n : setattr(self, 'postal_code', n.get_str_value()),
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
        writer.write_enum_value("countryCode", self.country_code)
        writer.write_str_value("county", self.county)
        writer.write_str_value("postalCode", self.postal_code)
        writer.write_str_value("stateOrProvince", self.state_or_province)
        writer.write_additional_data_value(self.additional_data)
    

