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

@dataclass
class Address(AdditionalDataHolder, Parsable):
    """
    This type is used to define an address. It is used by all containers in the Post-Order API that provide an address.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The first line of the street address. The first line of the street address is always used by containers using the <b>Address</b> type.
    address_line1: Optional[str] = None
    # The second line of the street address. This field is not always used, but it should be provided if applicable. It might be used for something like 'Suite Number' or 'Apt Number'.
    address_line2: Optional[str] = None
    # This enumeration value indicates whether the address is a business, a personal address, PO Box, or other type of address. This field is not always used by containers using the <b>Address</b> type.<br/><br/>The list of enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/AddressTypeEnum.html">AddressTypeEnum</a> type definition.
    address_type: Optional[str] = None
    # The city of the address. This field is always used by containers using the <b>Address</b> type.
    city: Optional[str] = None
    # This enumeration value indicates the country of the address. The three-letter country codes of the ISO 3166-1 Standard are used. This field is always used by containers using the <b>Address</b> type.<br/><br/>The list of two-digit country codes that may be returned in this field are defined in the <a href="/devzone/post-order/types/CountryCodeEnum.html">CountryCodeEnum</a> type definition.
    country: Optional[str] = None
    # The county of the address. This field is not always used, but it should be provided if applicable.
    county: Optional[str] = None
    # This Boolean field is returned as <code>true</code> if language transliteration was required.
    is_transliterated: Optional[bool] = None
    # This string value indicates a specific region or metropolitan area within a country in which the address resides. Not all countries have defined national regions.
    national_region: Optional[str] = None
    # The postal code of the address. This field is always used by containers using the <b>Address</b> type.
    postal_code: Optional[str] = None
    # This enumeration value indicates the language that the address has been transliterated into. This field is only returned if transliteration was required (and the <b>isTransliterated</b> field is <code>true</code>. Transliteration is required for languages that use special characters, such as Japanese, Chinese, or Arabic.<br/><br/>The list of language enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/LanguageScriptEnum.html">LanguageScriptEnum</a> type definition.
    script: Optional[str] = None
    # The state or province of the address. This field is always used by containers using the <b>Address</b> type.
    state_or_province: Optional[str] = None
    # This enumeration value indicates the language that the address has been transliterated from. This field is only returned if transliteration was required (and the <b>isTransliterated</b> field is 'true'. Transliteration is required for languages that use special characters, such as Japanese, Chinese, or Arabic.<br/><br/>The list of language enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/LanguageScriptEnum.html">LanguageScriptEnum</a> type definition.
    transliterated_from_script: Optional[str] = None
    # This string value indicates the region of the world in which the address resides. This field is not always used by containers using the <b>Address</b> type.<br/><br/>The list of world region enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/WorldRegionEnum.html">WorldRegionEnum</a> type definition.
    world_region: Optional[str] = None
    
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
        fields: dict[str, Callable[[Any], None]] = {
            "addressLine1": lambda n : setattr(self, 'address_line1', n.get_str_value()),
            "addressLine2": lambda n : setattr(self, 'address_line2', n.get_str_value()),
            "addressType": lambda n : setattr(self, 'address_type', n.get_str_value()),
            "city": lambda n : setattr(self, 'city', n.get_str_value()),
            "country": lambda n : setattr(self, 'country', n.get_str_value()),
            "county": lambda n : setattr(self, 'county', n.get_str_value()),
            "isTransliterated": lambda n : setattr(self, 'is_transliterated', n.get_bool_value()),
            "nationalRegion": lambda n : setattr(self, 'national_region', n.get_str_value()),
            "postalCode": lambda n : setattr(self, 'postal_code', n.get_str_value()),
            "script": lambda n : setattr(self, 'script', n.get_str_value()),
            "stateOrProvince": lambda n : setattr(self, 'state_or_province', n.get_str_value()),
            "transliteratedFromScript": lambda n : setattr(self, 'transliterated_from_script', n.get_str_value()),
            "worldRegion": lambda n : setattr(self, 'world_region', n.get_str_value()),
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
        writer.write_str_value("addressType", self.address_type)
        writer.write_str_value("city", self.city)
        writer.write_str_value("country", self.country)
        writer.write_str_value("county", self.county)
        writer.write_bool_value("isTransliterated", self.is_transliterated)
        writer.write_str_value("nationalRegion", self.national_region)
        writer.write_str_value("postalCode", self.postal_code)
        writer.write_str_value("script", self.script)
        writer.write_str_value("stateOrProvince", self.state_or_province)
        writer.write_str_value("transliteratedFromScript", self.transliterated_from_script)
        writer.write_str_value("worldRegion", self.world_region)
        writer.write_additional_data_value(self.additional_data)
    

