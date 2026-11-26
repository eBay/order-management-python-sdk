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
    from .cancel_request_state_enum import CancelRequestStateEnum

@dataclass
class CancelRequest(AdditionalDataHolder, Parsable):
    """
    This type contains information about a buyer request to cancel an order.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This string is the date and time that the order cancellation was completed, if applicable. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. This field is not returned until the cancellation request has actually been approved by the seller.<br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    cancel_completed_date: Optional[datetime.datetime] = None
    # This string value indicates the party who made the initial cancellation request. This is typically, either the 'Buyer' or 'Seller'. If a cancellation request has been made, this field should be returned.
    cancel_initiator: Optional[str] = None
    # This string indicates the reason why the <strong>cancelInitiator</strong> initiated the cancellation request. Cancellation reasons for a buyer might include 'order placed by mistake' or 'order won't arrive in time'. For a seller, a typical cancellation reason is 'out of stock'. If a cancellation request has been made, this field should be returned.
    cancel_reason: Optional[str] = None
    # This string vlaue is the unique identifier of the order cancellation request. This field is returned for each cancellation request.
    cancel_request_id: Optional[str] = None
    # The current stage or condition of the cancellation request. This field is returned for each cancellation request.
    cancel_request_state: Optional[CancelRequestStateEnum] = None
    # This string is the date and time that the order cancellation was requested. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. This field is returned for each cancellation request.<br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    cancel_requested_date: Optional[datetime.datetime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CancelRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CancelRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CancelRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cancel_request_state_enum import CancelRequestStateEnum

        from .cancel_request_state_enum import CancelRequestStateEnum

        fields: dict[str, Callable[[Any], None]] = {
            "cancelCompletedDate": lambda n : setattr(self, 'cancel_completed_date', n.get_datetime_value()),
            "cancelInitiator": lambda n : setattr(self, 'cancel_initiator', n.get_str_value()),
            "cancelReason": lambda n : setattr(self, 'cancel_reason', n.get_str_value()),
            "cancelRequestId": lambda n : setattr(self, 'cancel_request_id', n.get_str_value()),
            "cancelRequestState": lambda n : setattr(self, 'cancel_request_state', n.get_enum_value(CancelRequestStateEnum)),
            "cancelRequestedDate": lambda n : setattr(self, 'cancel_requested_date', n.get_datetime_value()),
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
        writer.write_datetime_value("cancelCompletedDate", self.cancel_completed_date)
        writer.write_str_value("cancelInitiator", self.cancel_initiator)
        writer.write_str_value("cancelReason", self.cancel_reason)
        writer.write_str_value("cancelRequestId", self.cancel_request_id)
        writer.write_enum_value("cancelRequestState", self.cancel_request_state)
        writer.write_datetime_value("cancelRequestedDate", self.cancel_requested_date)
        writer.write_additional_data_value(self.additional_data)
    

