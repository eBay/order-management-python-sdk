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
    from .amount import Amount
    from .collection_method_enum import CollectionMethodEnum
    from .ebay_tax_reference import EbayTaxReference
    from .tax_type_enum import TaxTypeEnum

@dataclass
class EbayCollectAndRemitTax(AdditionalDataHolder, Parsable):
    """
    This type contains information about the type and amount of tax that eBay will collect and remit to the state, province, country, or other taxing authority in the buyer's location, as required by that taxing authority.<br><br>'Collect and Remit' tax includes:<ul><li>US state-mandated sales tax</li><li>Federal and Provincial Sales Tax in Canada</li><li>'Goods and Services' tax in Canada, Australia, and New Zealand</li><li>VAT collected for the UK and EU countries</li></ul>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The monetary amount of the 'Collect and Remit' tax. This currently includes the following:<br><ul><li>US state-mandated sales tax</li><li>Federal and Provincial Sales Tax in Canada</li><li>'Goods and Services' tax in Canada, Australia, New Zealand, and Jersey</li><li>VAT collected for the UK, EU countries, Kazakhstan, and Belarus</li><li>Sales & Service Tax (SST) in Malaysia</li></ul><br><span class="tablenote"><strong>Note:</strong> If the corresponding <strong>taxType</strong> is <code>STATE_SALES_TAX</code>, <code>PROVINCE_SALES_TAX</code>, <code>GST</code>, <code>VAT</code>, or <code>SST</code> and the <strong>lineItems.taxes</strong> container also appears for this line item with the same tax amount, the order is subject to 'eBay Collect and Remit' tax. For orders that are subject to 'eBay Collect and Remit' tax, the tax amount in this field will be included in the <strong>lineItems.total</strong>, <strong>paymentSummary.payments.amount</strong>, <strong>paymentSummary.totalDueSeller</strong>, and <strong>pricingSummary.total</strong> fields.</span>
    amount: Optional[Amount] = None
    # This field indicates the collection method used to collect the 'Collect and Remit' tax for the order. This field is always returned for orders subject to 'Collect and Remit' tax, and its value is always <code>NET</code>.<br><br><span class="tablenote"><strong>Note:</strong> Although the <strong>collectionMethod</strong> field is returned for all orders subject to 'Collect and Remit' tax, the <strong>collectionMethod</strong> field and the <strong>CollectionMethodEnum</strong> type are not currently of any practical use, although this field may have use in the future. If and when the logic of this field is changed, this note will be updated and a note will also be added to the Release Notes.</span>
    collection_method: Optional[CollectionMethodEnum] = None
    # This container field describes the line-item level VAT tax details.<br>
    ebay_reference: Optional[EbayTaxReference] = None
    # The type of tax and fees that eBay will collect and remit to the taxing or fee authority. See the <strong>TaxTypeEnum</strong> type definition for more information about each tax or fee type.
    tax_type: Optional[TaxTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> EbayCollectAndRemitTax:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: EbayCollectAndRemitTax
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return EbayCollectAndRemitTax()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .collection_method_enum import CollectionMethodEnum
        from .ebay_tax_reference import EbayTaxReference
        from .tax_type_enum import TaxTypeEnum

        from .amount import Amount
        from .collection_method_enum import CollectionMethodEnum
        from .ebay_tax_reference import EbayTaxReference
        from .tax_type_enum import TaxTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(Amount)),
            "collectionMethod": lambda n : setattr(self, 'collection_method', n.get_enum_value(CollectionMethodEnum)),
            "ebayReference": lambda n : setattr(self, 'ebay_reference', n.get_object_value(EbayTaxReference)),
            "taxType": lambda n : setattr(self, 'tax_type', n.get_enum_value(TaxTypeEnum)),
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
        writer.write_object_value("amount", self.amount)
        writer.write_enum_value("collectionMethod", self.collection_method)
        writer.write_object_value("ebayReference", self.ebay_reference)
        writer.write_enum_value("taxType", self.tax_type)
        writer.write_additional_data_value(self.additional_data)
    

