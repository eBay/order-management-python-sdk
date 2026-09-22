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
    from .appeal_grant_status_enum import AppealGrantStatusEnum
    from .date_time import DateTime

@dataclass
class AppealDetails(AdditionalDataHolder, Parsable):
    """
    This type provides information related to the appeal of a case decision.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumeration value indicates why the appeal on the case decision was closed. This field will only be returned if an appeal was made on a case decision and this appeal has been closed.<br/><br/>The list of enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/AppealCloseReasonEnum.html">AppealCloseReasonEnum</a> type definition.
    appeal_close_reason_enum: Optional[str] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    appeal_date: Optional[DateTime] = None
    # This string value is a string representation of why the buyer or seller appealed the case decision. This field is only returned if the buyer or seller made an appeal on the case decision.
    appeal_reason_code: Optional[str] = None
    # This type is used to expressed dollar amounts and the currency used.
    appeal_refund_amount: Optional[Amount] = None
    # This enumeration type contains the possible outcomes of a case decision that has been appealed by the buyer or seller.
    appeal_status: Optional[AppealGrantStatusEnum] = None
    # This enumeration value indicates the current status of the appeal against the case decision.<br/><br/>The list of enumeration values that may be returned in this field are defined in the <a href="/devzone/post-order/types/AppealStatusEnum.html">AppealStatusEnum</a> type definition.
    appeal_status_enum: Optional[str] = None
    # This boolean field will be returned as <code>true</code> if the buyer or seller is eligible to appeal the decision on the case.
    eligible_for_appeal: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AppealDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AppealDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AppealDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .appeal_grant_status_enum import AppealGrantStatusEnum
        from .date_time import DateTime

        from .amount import Amount
        from .appeal_grant_status_enum import AppealGrantStatusEnum
        from .date_time import DateTime

        fields: dict[str, Callable[[Any], None]] = {
            "appealCloseReasonEnum": lambda n : setattr(self, 'appeal_close_reason_enum', n.get_str_value()),
            "appealDate": lambda n : setattr(self, 'appeal_date', n.get_object_value(DateTime)),
            "appealReasonCode": lambda n : setattr(self, 'appeal_reason_code', n.get_str_value()),
            "appealRefundAmount": lambda n : setattr(self, 'appeal_refund_amount', n.get_object_value(Amount)),
            "appealStatus": lambda n : setattr(self, 'appeal_status', n.get_enum_value(AppealGrantStatusEnum)),
            "appealStatusEnum": lambda n : setattr(self, 'appeal_status_enum', n.get_str_value()),
            "eligibleForAppeal": lambda n : setattr(self, 'eligible_for_appeal', n.get_bool_value()),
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
        writer.write_str_value("appealCloseReasonEnum", self.appeal_close_reason_enum)
        writer.write_object_value("appealDate", self.appeal_date)
        writer.write_str_value("appealReasonCode", self.appeal_reason_code)
        writer.write_object_value("appealRefundAmount", self.appeal_refund_amount)
        writer.write_enum_value("appealStatus", self.appeal_status)
        writer.write_str_value("appealStatusEnum", self.appeal_status_enum)
        writer.write_bool_value("eligibleForAppeal", self.eligible_for_appeal)
        writer.write_additional_data_value(self.additional_data)
    

