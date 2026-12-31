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
    from .payment_hold import PaymentHold
    from .payment_method_type_enum import PaymentMethodTypeEnum
    from .payment_status_enum import PaymentStatusEnum

@dataclass
class Payment(AdditionalDataHolder, Parsable):
    """
    This type is used to provide details about the seller payments for an order.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The amount that the seller receives for the order via the payment method mentioned in <strong>Payment.paymentMethod</strong>.<br><br><span class="tablenote"><strong>Note:</strong> For orders that are subject to eBay 'Collect and Remit' tax, which includes US state-mandated sales tax, Federal and Provincial Sales Tax in Canada, 'Goods and Services' tax in Canada, Australia, and New Zealand, and VAT collected for UK or EU, the 'Collect and Remit' tax amount for the order will be included in this <strong>amount.value</strong> field (and in the <strong>amount.convertedFromValue</strong> field if currency conversion is applicable).<br><br> To determine if 'Collect and Remit' taxes were added into this <strong>totalDueSeller</strong> value, the user can check for the corresponding <strong>lineItems.ebayCollectAndRemitTaxes</strong> and the <strong>lineItems.taxes</strong> containers in the response. If both of these containers appear for one or more line items in the response with the following <strong>taxType</strong> values, the 'Collect and Remit' tax amount that the buyer paid is included in this amount:<ul><li><code>STATE_SALES_TAX</code>: US</li><li><code>PROVINCE_SALES_TAX</code>: Provincial Sales Tax in Canada</li><li><code>GST</code>: Canada, Australia, and New Zealand</li><li><code>VAT</code>: UK and EU countries</li></ul></span>
    amount: Optional[Amount] = None
    # The date and time that the payment was received by the seller. This field will not be returned if the buyer has yet to pay for the order. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    payment_date: Optional[datetime.datetime] = None
    # This container is only returned if eBay is temporarily holding the seller's funds for the order. If a payment hold has been placed on the order, this container includes the reason for the payment hold, the expected release date of the funds into the seller's account, the current state of the hold, and as soon as the payment hold has been released, the actual release date.
    payment_holds: Optional[list[PaymentHold]] = None
    # The payment method used to pay for the order. See the <strong>PaymentMethodTypeEnum</strong> type for more information on the payment methods.<br><br><span class="tablenote"><strong>Note:</strong> Effective September 26, 2025, access to buyer payment details for U.S. users will be limited to select developers. All other developers will receive a value of "CustomCode" in place of buyer payment details. For more information, please refer to <a href="/api-docs/static/data-handling-update.html" target="_blank">Data Handling Compliance</a>.</span>
    payment_method: Optional[PaymentMethodTypeEnum] = None
    # This field is only returned if payment has been made by the buyer, and the <strong>paymentMethod</strong> is <code>ESCROW</code>. This field contains a special ID for ESCROW.
    payment_reference_id: Optional[str] = None
    # The enumeration value returned in this field indicates the status of the payment for the order. See the <strong>PaymentStatusEnum</strong> type definition for more information on the possible payment states.
    payment_status: Optional[PaymentStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Payment:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Payment
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Payment()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .payment_hold import PaymentHold
        from .payment_method_type_enum import PaymentMethodTypeEnum
        from .payment_status_enum import PaymentStatusEnum

        from .amount import Amount
        from .payment_hold import PaymentHold
        from .payment_method_type_enum import PaymentMethodTypeEnum
        from .payment_status_enum import PaymentStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(Amount)),
            "paymentDate": lambda n : setattr(self, 'payment_date', n.get_datetime_value()),
            "paymentHolds": lambda n : setattr(self, 'payment_holds', n.get_collection_of_object_values(PaymentHold)),
            "paymentMethod": lambda n : setattr(self, 'payment_method', n.get_enum_value(PaymentMethodTypeEnum)),
            "paymentReferenceId": lambda n : setattr(self, 'payment_reference_id', n.get_str_value()),
            "paymentStatus": lambda n : setattr(self, 'payment_status', n.get_enum_value(PaymentStatusEnum)),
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
        writer.write_datetime_value("paymentDate", self.payment_date)
        writer.write_collection_of_object_values("paymentHolds", self.payment_holds)
        writer.write_enum_value("paymentMethod", self.payment_method)
        writer.write_str_value("paymentReferenceId", self.payment_reference_id)
        writer.write_enum_value("paymentStatus", self.payment_status)
        writer.write_additional_data_value(self.additional_data)
    

