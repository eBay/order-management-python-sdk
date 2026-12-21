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
    from .cancel_request import CancelRequest
    from .cancel_state_enum import CancelStateEnum

@dataclass
class CancelStatus(AdditionalDataHolder, Parsable):
    """
    This type contains information about any requests that have been made to cancel an order.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array contains details of one or more buyer requests to cancel the order. <br><br><strong>For the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> method:</strong>  This array is returned but is always empty.<br><br><strong>For the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorder" target="_blank">getOrder</a> method:</strong> This array is returned fully populated with information about any cancellation requests.
    cancel_requests: Optional[list[CancelRequest]] = None
    # The state of the order with regard to cancellation. This field is always returned, and if there are no cancellation requests, a value of <code>NONE_REQUESTED</code> is returned. 
    cancel_state: Optional[CancelStateEnum] = None
    # The date and time the order was cancelled, if applicable. This timestamp is in <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2015-08-04T19:09:02.768Z</code>
    cancelled_date: Optional[datetime.datetime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CancelStatus:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CancelStatus
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CancelStatus()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cancel_request import CancelRequest
        from .cancel_state_enum import CancelStateEnum

        from .cancel_request import CancelRequest
        from .cancel_state_enum import CancelStateEnum

        fields: dict[str, Callable[[Any], None]] = {
            "cancelRequests": lambda n : setattr(self, 'cancel_requests', n.get_collection_of_object_values(CancelRequest)),
            "cancelState": lambda n : setattr(self, 'cancel_state', n.get_enum_value(CancelStateEnum)),
            "cancelledDate": lambda n : setattr(self, 'cancelled_date', n.get_datetime_value()),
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
        writer.write_collection_of_object_values("cancelRequests", self.cancel_requests)
        writer.write_enum_value("cancelState", self.cancel_state)
        writer.write_datetime_value("cancelledDate", self.cancelled_date)
        writer.write_additional_data_value(self.additional_data)
    

