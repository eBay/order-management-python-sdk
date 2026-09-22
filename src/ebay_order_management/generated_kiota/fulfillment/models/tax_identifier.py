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
    from .tax_identifier_type_enum import TaxIdentifierTypeEnum

@dataclass
class TaxIdentifier(AdditionalDataHolder, Parsable):
    """
    This type is used by the <strong>taxIdentifier</strong> container that is returned in <strong>getOrder</strong>. The <strong>taxIdentifier</strong> container consists of taxpayer identification information for buyers from Italy, Spain, or Guatemala. It is currently only returned for orders occurring on the eBay Italy or eBay Spain marketplaces.<br><br><span class="tablenote"><strong>Note:</strong> Currently, the <strong>taxIdentifier</strong> container is only returned in <strong>getOrder</strong> and not in <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a>. So, if a seller wanted to view a buyer's tax information for a particular order returned in <strong>getOrders</strong>, that seller would need to use the <strong>orderId</strong> value for that particular order, and then run a <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorder" target="_blank">getOrder</a> call against that order ID. </span>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This two-letter code indicates the country that issued the buyer's tax ID. The country that the two-letter code represents can be found in the <strong>CountryCodeEnum</strong> type or in the  <a href="https://www.iso.org/iso-3166-country-codes.html" target="_blank">ISO 3166</a> standard.
    issuing_country: Optional[CountryCodeEnum] = None
    # This enumeration value indicates the type of tax identification being used for the buyer. The different tax types are defined in the <strong>TaxIdentifierTypeEnum</strong> type.
    tax_identifier_type: Optional[TaxIdentifierTypeEnum] = None
    # This value is the unique tax ID associated with the buyer. The type of tax identification is shown in the <strong>taxIdentifierType</strong> field.
    taxpayer_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TaxIdentifier:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TaxIdentifier
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TaxIdentifier()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .country_code_enum import CountryCodeEnum
        from .tax_identifier_type_enum import TaxIdentifierTypeEnum

        from .country_code_enum import CountryCodeEnum
        from .tax_identifier_type_enum import TaxIdentifierTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "issuingCountry": lambda n : setattr(self, 'issuing_country', n.get_enum_value(CountryCodeEnum)),
            "taxIdentifierType": lambda n : setattr(self, 'tax_identifier_type', n.get_enum_value(TaxIdentifierTypeEnum)),
            "taxpayerId": lambda n : setattr(self, 'taxpayer_id', n.get_str_value()),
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
        writer.write_enum_value("issuingCountry", self.issuing_country)
        writer.write_enum_value("taxIdentifierType", self.tax_identifier_type)
        writer.write_str_value("taxpayerId", self.taxpayer_id)
        writer.write_additional_data_value(self.additional_data)
    

