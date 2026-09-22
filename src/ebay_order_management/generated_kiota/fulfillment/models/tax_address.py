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
class TaxAddress(AdditionalDataHolder, Parsable):
    """
    This container consists of address information that can be used by sellers for tax purposes.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The city name that can be used by sellers for tax purposes.
    city: Optional[str] = None
    # The country code that can be used by sellers for tax purposes, represented as a two-letter ISO 3166&#8209;1 alpha&#8209;2 country code. For example, <strong>US</strong> represents the United States, and <strong>DE</strong> represents Germany.
    country_code: Optional[CountryCodeEnum] = None
    # The postal code that can be used by sellers for tax purposes. Usually referred to as ZIP codes in the US.
    postal_code: Optional[str] = None
    # The state name that can be used by sellers for tax purposes.
    state_or_province: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TaxAddress:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TaxAddress
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TaxAddress()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .country_code_enum import CountryCodeEnum

        from .country_code_enum import CountryCodeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "city": lambda n : setattr(self, 'city', n.get_str_value()),
            "countryCode": lambda n : setattr(self, 'country_code', n.get_enum_value(CountryCodeEnum)),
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
        writer.write_str_value("city", self.city)
        writer.write_enum_value("countryCode", self.country_code)
        writer.write_str_value("postalCode", self.postal_code)
        writer.write_str_value("stateOrProvince", self.state_or_province)
        writer.write_additional_data_value(self.additional_data)
    

