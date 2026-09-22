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
class Amount(AdditionalDataHolder, Parsable):
    """
    This type is used to expressed dollar amounts and the currency used.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The three-letter <a href="https://www.iso.org/iso-4217-currency-codes.html " target="_blank">ISO 4217</a> code representing the currency of the amount in the <b> convertedFromValue</b> field. This value is the pre-conversion currency.<br/><br/>If no conversion occurs, this should not be populated.<br/><br/>The list of three-digit currency codes that may be returned in this field are defined in the <a href="/devzone/post-order/types/CurrencyCodeEnum.html">CurrencyCodeEnum</a> type definition.
    converted_from_currency: Optional[str] = None
    # The monetary amount before any conversion is performed, in the currency specified by the <b> convertedFromCurrency</b> field. This value is the pre-conversion amount. The <b> value</b> field contains the converted amount of this value, in the currency specified by the <b> currency</b> field.<br/><br/>If no conversion occurs, this should not be populated.
    converted_from_value: Optional[float] = None
    # A three-letter <a href="https://www.iso.org/iso-4217-currency-codes.html " target="_blank">ISO 4217</a> code that indicates the currency of the amount in the <b>value</b> field. This field is always returned with any container using <b>Amount</b> type.<br/><br/>The list of three-digit currency codes that may be returned in this field are defined in the <a href="/devzone/post-order/types/CurrencyCodeEnum.html">CurrencyCodeEnum</a> type definition.
    currency: Optional[str] = None
    # This field shows the exchange rate used to convert the amount in the <b>convertedFromValue</b> field to amount in the <b>value</b> field. This field is only returned when eBay does a currency version.
    exchange_rate: Optional[str] = None
    # The monetary amount, in the currency specified by the <b>currency</b> field. This field is always returned with any container using <b>Amount</b> type.
    value: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Amount:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Amount
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Amount()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "convertedFromCurrency": lambda n : setattr(self, 'converted_from_currency', n.get_str_value()),
            "convertedFromValue": lambda n : setattr(self, 'converted_from_value', n.get_float_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
            "exchangeRate": lambda n : setattr(self, 'exchange_rate', n.get_str_value()),
            "value": lambda n : setattr(self, 'value', n.get_float_value()),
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
        writer.write_str_value("convertedFromCurrency", self.converted_from_currency)
        writer.write_float_value("convertedFromValue", self.converted_from_value)
        writer.write_str_value("currency", self.currency)
        writer.write_str_value("exchangeRate", self.exchange_rate)
        writer.write_float_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

