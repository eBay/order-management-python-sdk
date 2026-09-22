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
    from .currency_code_enum import CurrencyCodeEnum

@dataclass
class DisputeAmount(AdditionalDataHolder, Parsable):
    """
    This type defines the monetary value of an amount. It can provide the amount in both the currency used on the eBay site where an item is being offered and the conversion of that value into another currency, if applicable.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The three-letter <a href="https://www.iso.org/iso-4217-currency-codes.html" target="_blank">ISO 4217</a> code representing the currency of the amount in the <strong> convertedFromValue</strong> field. This value is the pre-conversion currency.<br><br>This field is only returned if/when currency conversion was applied by eBay.
    converted_from_currency: Optional[CurrencyCodeEnum] = None
    # The monetary amount before any conversion is performed, in the currency specified by the <strong> convertedFromCurrency</strong> field. This value is the pre-conversion amount. The <strong> value</strong> field contains the converted amount of this value, in the currency specified by the <strong> currency</strong> field.<br><br>This field is only returned if/when currency conversion was applied by eBay.
    converted_from_value: Optional[str] = None
    # A three-letter <a href="https://www.iso.org/iso-4217-currency-codes.html" title="https://www.iso.org " target="_blank">ISO 4217</a> code that indicates the currency of the amount in the <strong>value</strong> field. This field is always returned with any container using <strong>Amount</strong> type. <br><br><strong>Default</strong>: The currency of the authenticated user's country.
    currency: Optional[CurrencyCodeEnum] = None
    # The exchange rate used for the monetary conversion. This field shows the exchange rate used to convert the dollar value in the <strong>value</strong> field from the dollar value in the <strong>convertedFromValue</strong> field.<br><br>This field is only returned if/when currency conversion was applied by eBay.
    exchange_rate: Optional[str] = None
    # The monetary amount, in the currency specified by the <strong>currency</strong> field. This field is always returned with any container using <strong>Amount</strong> type.
    value: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DisputeAmount:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DisputeAmount
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DisputeAmount()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .currency_code_enum import CurrencyCodeEnum

        from .currency_code_enum import CurrencyCodeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "convertedFromCurrency": lambda n : setattr(self, 'converted_from_currency', n.get_enum_value(CurrencyCodeEnum)),
            "convertedFromValue": lambda n : setattr(self, 'converted_from_value', n.get_str_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_enum_value(CurrencyCodeEnum)),
            "exchangeRate": lambda n : setattr(self, 'exchange_rate', n.get_str_value()),
            "value": lambda n : setattr(self, 'value', n.get_str_value()),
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
        writer.write_enum_value("convertedFromCurrency", self.converted_from_currency)
        writer.write_str_value("convertedFromValue", self.converted_from_value)
        writer.write_enum_value("currency", self.currency)
        writer.write_str_value("exchangeRate", self.exchange_rate)
        writer.write_str_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

