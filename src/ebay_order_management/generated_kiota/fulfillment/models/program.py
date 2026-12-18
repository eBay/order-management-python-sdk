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
    from .ebay_fulfillment_program import EbayFulfillmentProgram
    from .ebay_international_shipping import EbayInternationalShipping
    from .ebay_shipping import EbayShipping
    from .ebay_vault_program import EbayVaultProgram
    from .post_sale_authentication_program import PostSaleAuthenticationProgram

@dataclass
class Program(AdditionalDataHolder, Parsable):
    """
    This type is returned for order line items eligible for the Authenticity Guarantee service and/or for order line items fulfilled by the eBay Fulfillment program or eBay shipping.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field is returned when the third-party authenticator performs the authentication verification inspection on the order line item. Different values will be returned based on whether the item passed or failed the authentication verification inspection.
    authenticity_verification: Optional[PostSaleAuthenticationProgram] = None
    # This container is returned if the order is being fulfilled through eBay International Shipping.
    ebay_international_shipping: Optional[EbayInternationalShipping] = None
    # This container is returned only if the order is an eBay shipping order. It consists of a field that indicates the provider of a shipping label for this order.
    ebay_shipping: Optional[EbayShipping] = None
    # This field provides information about the PSA vault (formerly called eBay Vault) program that has been selected for an order. This is returned only for those items that are eligible for the PSA Vault Program.
    ebay_vault: Optional[EbayVaultProgram] = None
    # This field provides details about an order line item being handled by eBay fulfillment. It is only returned for paid orders being fulfilled by eBay or an eBay fulfillment partner.
    fulfillment_program: Optional[EbayFulfillmentProgram] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Program:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Program
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Program()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ebay_fulfillment_program import EbayFulfillmentProgram
        from .ebay_international_shipping import EbayInternationalShipping
        from .ebay_shipping import EbayShipping
        from .ebay_vault_program import EbayVaultProgram
        from .post_sale_authentication_program import PostSaleAuthenticationProgram

        from .ebay_fulfillment_program import EbayFulfillmentProgram
        from .ebay_international_shipping import EbayInternationalShipping
        from .ebay_shipping import EbayShipping
        from .ebay_vault_program import EbayVaultProgram
        from .post_sale_authentication_program import PostSaleAuthenticationProgram

        fields: dict[str, Callable[[Any], None]] = {
            "authenticityVerification": lambda n : setattr(self, 'authenticity_verification', n.get_object_value(PostSaleAuthenticationProgram)),
            "ebayInternationalShipping": lambda n : setattr(self, 'ebay_international_shipping', n.get_object_value(EbayInternationalShipping)),
            "ebayShipping": lambda n : setattr(self, 'ebay_shipping', n.get_object_value(EbayShipping)),
            "ebayVault": lambda n : setattr(self, 'ebay_vault', n.get_object_value(EbayVaultProgram)),
            "fulfillmentProgram": lambda n : setattr(self, 'fulfillment_program', n.get_object_value(EbayFulfillmentProgram)),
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
        writer.write_object_value("authenticityVerification", self.authenticity_verification)
        writer.write_object_value("ebayInternationalShipping", self.ebay_international_shipping)
        writer.write_object_value("ebayShipping", self.ebay_shipping)
        writer.write_object_value("ebayVault", self.ebay_vault)
        writer.write_object_value("fulfillmentProgram", self.fulfillment_program)
        writer.write_additional_data_value(self.additional_data)
    

