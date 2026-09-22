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
    from .charge_type_enum import ChargeTypeEnum

@dataclass
class Charge(AdditionalDataHolder, Parsable):
    """
    This type is used to display the charge type and the amount of the charge against the buyer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container shows the amount and currency of the charge.
    amount: Optional[Amount] = None
    # This field shows the type of buyer charge. <br> <br> <span class="tablenote"> <strong> Note: </strong> Currently, the only supported charge type is <code>BUYER_PROTECTION</code>. </span>
    charge_type: Optional[ChargeTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Charge:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Charge
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Charge()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .charge_type_enum import ChargeTypeEnum

        from .amount import Amount
        from .charge_type_enum import ChargeTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(Amount)),
            "chargeType": lambda n : setattr(self, 'charge_type', n.get_enum_value(ChargeTypeEnum)),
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
        writer.write_enum_value("chargeType", self.charge_type)
        writer.write_additional_data_value(self.additional_data)
    

