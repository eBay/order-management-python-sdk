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
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .amount import Amount
    from .seller_actions_to_release import SellerActionsToRelease

@dataclass
class PaymentHold(AdditionalDataHolder, Parsable):
    """
    This type contains information about a hold placed on a payment to a seller for an order, including the reason why the buyer's payment for the order is being held, the expected release date of the funds into the seller's account, the current state of the hold, the actual release date if the payment has been released, and possible actions the seller can take to expedite the payout of funds into their account.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The date and time that the payment being held is expected to be released to the seller. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. This field will be returned if known by eBay. <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    expected_release_date: Optional[datetime.datetime] = None
    # The monetary amount of the payment being held. This field is always returned with the <strong>paymentHolds</strong> array. 
    hold_amount: Optional[Amount] = None
    # The reason that the payment is being held. A seller's payment may be held for a number of reasons, including when the seller is new, the seller's level is below standard, or if a return case or 'Significantly not as described' case is pending against the seller. This field is always returned with the <strong>paymentHolds</strong> array.
    hold_reason: Optional[str] = None
    # The current stage or condition of the hold. This field is always returned with the <strong>paymentHolds</strong> array.<br><br><strong>Applicable values:</strong><ul><li><code>HELD</code></li><li><code>HELD_PENDING</code></li><li><code>NOT_HELD</code></li><li><code>RELEASE_CONFIRMED</code></li><li><code>RELEASE_FAILED</code></li><li><code>RELEASE_PENDING</code></li><li><code>RELEASED</code></li></ul>
    hold_state: Optional[str] = None
    # The date and time that the payment being held was actually released to the seller. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. This field is not returned until the seller's payment is actually released into the seller's account.<br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    release_date: Optional[datetime.datetime] = None
    # A list of one or more possible actions that the seller can take to expedite the release of the payment hold.
    seller_actions_to_release: Optional[list[SellerActionsToRelease]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PaymentHold:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PaymentHold
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PaymentHold()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .seller_actions_to_release import SellerActionsToRelease

        from .amount import Amount
        from .seller_actions_to_release import SellerActionsToRelease

        fields: dict[str, Callable[[Any], None]] = {
            "expectedReleaseDate": lambda n : setattr(self, 'expected_release_date', n.get_datetime_value()),
            "holdAmount": lambda n : setattr(self, 'hold_amount', n.get_object_value(Amount)),
            "holdReason": lambda n : setattr(self, 'hold_reason', n.get_str_value()),
            "holdState": lambda n : setattr(self, 'hold_state', n.get_str_value()),
            "releaseDate": lambda n : setattr(self, 'release_date', n.get_datetime_value()),
            "sellerActionsToRelease": lambda n : setattr(self, 'seller_actions_to_release', n.get_collection_of_object_values(SellerActionsToRelease)),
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
        writer.write_datetime_value("expectedReleaseDate", self.expected_release_date)
        writer.write_object_value("holdAmount", self.hold_amount)
        writer.write_str_value("holdReason", self.hold_reason)
        writer.write_str_value("holdState", self.hold_state)
        writer.write_datetime_value("releaseDate", self.release_date)
        writer.write_collection_of_object_values("sellerActionsToRelease", self.seller_actions_to_release)
        writer.write_additional_data_value(self.additional_data)
    

