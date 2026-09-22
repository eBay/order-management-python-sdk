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
class Address(AdditionalDataHolder, Parsable):
    """
    This type contains the details of a geographical address.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The first line of the street address.<br><br><span class="tablenote"><strong>Note:</strong> <strong>addressLine1</strong> will not be returned for any order that is more than 90 days old.</span>
    address_line1: Optional[str] = None
    # The second line of the street address. This field can be used for additional address information, such as a suite or apartment number. This field will be returned if defined for the shipping address.<br><br><span class="tablenote"><strong>Note:</strong> <strong>addressLine2</strong> will not be returned for any order that is more than 90 days old.</span>
    address_line2: Optional[str] = None
    # The city of the shipping destination.
    city: Optional[str] = None
    # The country of the shipping destination, represented as a two-letter ISO 3166&#8209;1 alpha&#8209;2 country code. For example, <code>US</code> represents the United States, and <code>DE</code> represents Germany.
    country_code: Optional[CountryCodeEnum] = None
    # The county of the shipping destination. Counties typically, but not always, contain multiple cities or towns. This field is returned if known/available.
    county: Optional[str] = None
    # The postal code of the shipping destination. This is usually referred to as ZIP codes in the US. Most countries have postal codes, but not all. The postal code will be returned, if applicable.
    postal_code: Optional[str] = None
    # The state or province of the shipping destination. Most countries have states or provinces, but not all. The state or province will be returned if applicable.
    state_or_province: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Address:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Address
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Address()
    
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
    

