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
    from .extended_contact import ExtendedContact
    from .external_id import ExternalId
    from .tax_address import TaxAddress
    from .tax_identifier import TaxIdentifier

@dataclass
class Buyer(AdditionalDataHolder, Parsable):
    """
    This type contains information about the order's buyer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is the buyer's contact information that includes the buyer's name, email, phone number, and address.
    buyer_registration_address: Optional[ExtendedContact] = None
    # The external identifiers associated with the buyer.
    external_ids: Optional[list[ExternalId]] = None
    # This container consists of address information that can be used by sellers for tax purpose.<br><br><span class="tablenote"><strong>Note:</strong> When using the eBay vault program, if an item is shipped to a vault, the tax address will be the vault address.</span>
    tax_address: Optional[TaxAddress] = None
    # This container consists of taxpayer identification information for buyers from Italy, Spain, or Guatemala. It is currently only returned for orders occurring on the eBay Italy or eBay Spain marketplaces.<br><br><span class="tablenote"><strong>Note:</strong> Currently, the <strong>taxIdentifier</strong> container is only returned in <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorder" target="_blank">getOrder</a> and not in <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a>. So, if a seller wants to view a buyer's tax information for a particular order returned in <strong>getOrders</strong>, that seller would need to use the <strong>orderId</strong> value for that particular order and then run a <strong>getOrder</strong> call against that order ID. </span>
    tax_identifier: Optional[TaxIdentifier] = None
    # The buyer's eBay user ID.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, select developers will no longer receive username data for U.S. users through this field. Instead, an immutable user ID will be returned in its place. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>.</span>
    username: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Buyer:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Buyer
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Buyer()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .extended_contact import ExtendedContact
        from .external_id import ExternalId
        from .tax_address import TaxAddress
        from .tax_identifier import TaxIdentifier

        from .extended_contact import ExtendedContact
        from .external_id import ExternalId
        from .tax_address import TaxAddress
        from .tax_identifier import TaxIdentifier

        fields: dict[str, Callable[[Any], None]] = {
            "buyerRegistrationAddress": lambda n : setattr(self, 'buyer_registration_address', n.get_object_value(ExtendedContact)),
            "externalIds": lambda n : setattr(self, 'external_ids', n.get_collection_of_object_values(ExternalId)),
            "taxAddress": lambda n : setattr(self, 'tax_address', n.get_object_value(TaxAddress)),
            "taxIdentifier": lambda n : setattr(self, 'tax_identifier', n.get_object_value(TaxIdentifier)),
            "username": lambda n : setattr(self, 'username', n.get_str_value()),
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
        writer.write_object_value("buyerRegistrationAddress", self.buyer_registration_address)
        writer.write_collection_of_object_values("externalIds", self.external_ids)
        writer.write_object_value("taxAddress", self.tax_address)
        writer.write_object_value("taxIdentifier", self.tax_identifier)
        writer.write_str_value("username", self.username)
        writer.write_additional_data_value(self.additional_data)
    

