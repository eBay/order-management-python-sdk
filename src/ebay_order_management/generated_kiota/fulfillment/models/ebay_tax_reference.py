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
class EbayTaxReference(AdditionalDataHolder, Parsable):
    """
    This type describes the VAT tax details. The eBay VAT tax type and the eBay VAT identifier number will be returned if a VAT tax is applicable for the order.<br>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field value is returned to indicate the VAT tax type, which will vary by country/region. This string value will be one of the following:<ul><li><code>ABN</code>: If this string is returned, the ID in the <strong>value</strong> field is an Australia tax ID.</li><li><code>DDG</code>: If this string is returned, it indicates that tax has been collected and remitted for Digitally Delivered Goods (DDG).</li><li><code>IOSS</code>: If this string is returned, the ID in the <strong>value</strong> field is an eBay EU or UK IOSS number.</li><li><code>IRD</code>: If this string is returned, the ID in the <strong>value</strong> field is an eBay New Zealand tax ID.</li><li><code>SST</code>: If this string is returned, the ID in the <strong>value</strong> field is an eBay Malaysia taxNumber.</li><li><code>OSS</code>: If this string is returned, the ID in the <strong>value</strong> field is an eBay Germany VAT ID.</li><li><code>VOEC</code>: If this string is returned, the ID in the <strong>value</strong> field is an eBay Norway tax ID.</li></ul>
    name: Optional[str] = None
    # The value returned in this field is the VAT identifier number (VATIN), which will vary by country/region. This field will be returned if VAT tax is applicable for the order. The <strong>name</strong> field indicates the VAT tax type, which will vary by country/region: <ul><li><strong>ABN</strong>: eBay AU tax ID</li><li><strong>IOSS</strong>: eBay EU IOSS number/eBay UK IOSS number</li><li><strong>IRD</strong>: eBay NZ tax ID</li><li><strong>OSS</strong>: eBay DE VAT ID</li><li><strong>SST</strong>: eBay MY taxNumber</li><li><strong>VOEC</strong>: eBay NO number</li></ul>
    value: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EbayTaxReference:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EbayTaxReference
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return EbayTaxReference()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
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
        writer.write_str_value("name", self.name)
        writer.write_str_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

