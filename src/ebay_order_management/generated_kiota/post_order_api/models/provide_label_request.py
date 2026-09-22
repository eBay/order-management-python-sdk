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
    from .date_time import DateTime
    from .label_action_enum import LabelActionEnum
    from .no_seller_upload_label_reason_enum import NoSellerUploadLabelReasonEnum
    from .text import Text

@dataclass
class ProvideLabelRequest(AdditionalDataHolder, Parsable):
    """
    The base request type of the <b>POST /post-order/v2/return/{returnId}/add_shipping_label</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # One of the values defined in the <a href="/devzone/post-order/types/ShippingCarrierEnum.html">ShippingCarrierEnum</a> type definition must be used in this field to indicate the shipping carrier that will be used to ship the return item. This field is conditionally required if the <b>POST /post-order/v2/return/{returnId}/add_shipping_label</b> method is being used to initiate an eBay shipping label. Otherwise, the <b>carrierName</b> field can be used to indicate which shipping carrier will be used. <br/><br/>Note that the <a href="/devzone/post-order/types/ShippingCarrierEnum.html">ShippingCarrierEnum</a> type defines enumeration values for some popular shipping carriers for the US, UK, Germany, Canada, and Australia, but it is not a complete global list. 
    carrier_enum: Optional[str] = None
    # This field is used to show the name of the shipping carrier.
    carrier_name: Optional[str] = None
    # This type is used by all containers that consist of text that is input by the buyer or seller.
    comments: Optional[Text] = None
    # The unique ID of a file attached to the return request. This field may be used if the seller has associated a shipping label related file to the return request.
    file_id: Optional[str] = None
    # This field should be provided and set to <code>true</code> if the seller has already provided the buyer with a return shipping label. This field is generally provided if the <b>labelAction</b> value is set to <code>MARK_AS_SENT</code>.
    forward_shipping_label_provided: Optional[bool] = None
    # This enumerated type lists the actions that may be specified in the <b>labelAction</b> field in the request of the <b>POST /post-order/v2/return/{returnId}/add_shipping_label</b> method.
    label_action: Optional[LabelActionEnum] = None
    # This type is used by all fields that require a timestamp, both in UTC and as a formatted value.
    label_sent_date: Optional[DateTime] = None
    # This enumerated type lists the possible values that a seller  can provide in the <b>noLabelReason</b> field of the <b>POST /post-order/v2/return/{returnId}/add_shipping_label</b> to indicate the reason why a shipping label is not being supplied to the buyer.
    no_label_reason: Optional[NoSellerUploadLabelReasonEnum] = None
    # This type is used to expressed dollar amounts and the currency used.
    return_label_cost: Optional[Amount] = None
    # The tracking number on the shipping label. If providing the tracking number, the shipping carrier must also be provided through the <b>carrierEnum</b> field.
    tracking_number: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ProvideLabelRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ProvideLabelRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ProvideLabelRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .date_time import DateTime
        from .label_action_enum import LabelActionEnum
        from .no_seller_upload_label_reason_enum import NoSellerUploadLabelReasonEnum
        from .text import Text

        from .amount import Amount
        from .date_time import DateTime
        from .label_action_enum import LabelActionEnum
        from .no_seller_upload_label_reason_enum import NoSellerUploadLabelReasonEnum
        from .text import Text

        fields: dict[str, Callable[[Any], None]] = {
            "carrierEnum": lambda n : setattr(self, 'carrier_enum', n.get_str_value()),
            "carrierName": lambda n : setattr(self, 'carrier_name', n.get_str_value()),
            "comments": lambda n : setattr(self, 'comments', n.get_object_value(Text)),
            "fileId": lambda n : setattr(self, 'file_id', n.get_str_value()),
            "forwardShippingLabelProvided": lambda n : setattr(self, 'forward_shipping_label_provided', n.get_bool_value()),
            "labelAction": lambda n : setattr(self, 'label_action', n.get_enum_value(LabelActionEnum)),
            "labelSentDate": lambda n : setattr(self, 'label_sent_date', n.get_object_value(DateTime)),
            "noLabelReason": lambda n : setattr(self, 'no_label_reason', n.get_enum_value(NoSellerUploadLabelReasonEnum)),
            "returnLabelCost": lambda n : setattr(self, 'return_label_cost', n.get_object_value(Amount)),
            "trackingNumber": lambda n : setattr(self, 'tracking_number', n.get_str_value()),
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
        writer.write_str_value("carrierEnum", self.carrier_enum)
        writer.write_str_value("carrierName", self.carrier_name)
        writer.write_object_value("comments", self.comments)
        writer.write_str_value("fileId", self.file_id)
        writer.write_bool_value("forwardShippingLabelProvided", self.forward_shipping_label_provided)
        writer.write_enum_value("labelAction", self.label_action)
        writer.write_object_value("labelSentDate", self.label_sent_date)
        writer.write_enum_value("noLabelReason", self.no_label_reason)
        writer.write_object_value("returnLabelCost", self.return_label_cost)
        writer.write_str_value("trackingNumber", self.tracking_number)
        writer.write_additional_data_value(self.additional_data)
    

