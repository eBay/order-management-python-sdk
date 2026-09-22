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
    from .additional_option import AdditionalOption
    from .amount import Amount
    from .pickup_type_enum import PickupTypeEnum

@dataclass
class PurchasedRate(AdditionalDataHolder, Parsable):
    """
    The "rate" that has been selected and purchased for the shipment, as referenced by the <strong>rateId</strong> value.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of additional, optional features that have been purchased for the shipment.
    additional_options: Optional[list[AdditionalOption]] = None
    # The amount of the "base cost" for the shipment as set by the given carrier for the specified service. This cost excludes any additional costs accrued from the addition of any optional shipping options.
    base_shipping_cost: Optional[Amount] = None
    # The time zone of the destination according to <a href="https://www.iana.org/time-zones " target="_blank">Time Zone Database</a>. For example, "America/Los_Angeles".
    destination_time_zone: Optional[str] = None
    # A string value representing maximum (latest) estimated delivery time, formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org" target="_blank">ISO 8601</a> string, which is based on the 24-hour Coordinated Universal Time (UTC) clock.  <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2018-08-20T07:09:00.000Z</code>
    max_estimated_delivery_date: Optional[str] = None
    # A string value representing minimum (earliest) estimated delivery time, formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org" target="_blank">ISO 8601</a> UTC string.
    min_estimated_delivery_date: Optional[str] = None
    # A list of pickup networks compatible with the shipping service.
    pickup_networks: Optional[list[str]] = None
    # This unique eBay-assigned ID value is returned only if the shipment has been configured for a scheduled pickup.
    pickup_slot_id: Optional[str] = None
    # The type of pickup or drop-off configured for the shipment.
    pickup_type: Optional[PickupTypeEnum] = None
    # The eBay-generated ID of the shipping rate that the seller has chosen to purchase for the shipment.
    rate_id: Optional[str] = None
    # The ID code for the carrier that was selected for the package shipment.
    shipping_carrier_code: Optional[str] = None
    # The name of the shipping carrier.
    shipping_carrier_name: Optional[str] = None
    # The unique eBay-generated ID of the <i>shipping quote</i> from which the seller selected a shipping rate (<strong>rateId</strong>).
    shipping_quote_id: Optional[str] = None
    # String ID code for the shipping service selected for the package shipment. This is a service that the shipping carrier supplies.
    shipping_service_code: Optional[str] = None
    # The name of the shipping service.
    shipping_service_name: Optional[str] = None
    # The total shipping cost, which is the sum cost of the base shipping cost and the cost of all the selected shipping options.
    total_shipping_cost: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PurchasedRate:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PurchasedRate
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PurchasedRate()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .additional_option import AdditionalOption
        from .amount import Amount
        from .pickup_type_enum import PickupTypeEnum

        from .additional_option import AdditionalOption
        from .amount import Amount
        from .pickup_type_enum import PickupTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "additionalOptions": lambda n : setattr(self, 'additional_options', n.get_collection_of_object_values(AdditionalOption)),
            "baseShippingCost": lambda n : setattr(self, 'base_shipping_cost', n.get_object_value(Amount)),
            "destinationTimeZone": lambda n : setattr(self, 'destination_time_zone', n.get_str_value()),
            "maxEstimatedDeliveryDate": lambda n : setattr(self, 'max_estimated_delivery_date', n.get_str_value()),
            "minEstimatedDeliveryDate": lambda n : setattr(self, 'min_estimated_delivery_date', n.get_str_value()),
            "pickupNetworks": lambda n : setattr(self, 'pickup_networks', n.get_collection_of_primitive_values(str)),
            "pickupSlotId": lambda n : setattr(self, 'pickup_slot_id', n.get_str_value()),
            "pickupType": lambda n : setattr(self, 'pickup_type', n.get_enum_value(PickupTypeEnum)),
            "rateId": lambda n : setattr(self, 'rate_id', n.get_str_value()),
            "shippingCarrierCode": lambda n : setattr(self, 'shipping_carrier_code', n.get_str_value()),
            "shippingCarrierName": lambda n : setattr(self, 'shipping_carrier_name', n.get_str_value()),
            "shippingQuoteId": lambda n : setattr(self, 'shipping_quote_id', n.get_str_value()),
            "shippingServiceCode": lambda n : setattr(self, 'shipping_service_code', n.get_str_value()),
            "shippingServiceName": lambda n : setattr(self, 'shipping_service_name', n.get_str_value()),
            "totalShippingCost": lambda n : setattr(self, 'total_shipping_cost', n.get_object_value(Amount)),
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
        writer.write_collection_of_object_values("additionalOptions", self.additional_options)
        writer.write_object_value("baseShippingCost", self.base_shipping_cost)
        writer.write_str_value("destinationTimeZone", self.destination_time_zone)
        writer.write_str_value("maxEstimatedDeliveryDate", self.max_estimated_delivery_date)
        writer.write_str_value("minEstimatedDeliveryDate", self.min_estimated_delivery_date)
        writer.write_collection_of_primitive_values("pickupNetworks", self.pickup_networks)
        writer.write_str_value("pickupSlotId", self.pickup_slot_id)
        writer.write_enum_value("pickupType", self.pickup_type)
        writer.write_str_value("rateId", self.rate_id)
        writer.write_str_value("shippingCarrierCode", self.shipping_carrier_code)
        writer.write_str_value("shippingCarrierName", self.shipping_carrier_name)
        writer.write_str_value("shippingQuoteId", self.shipping_quote_id)
        writer.write_str_value("shippingServiceCode", self.shipping_service_code)
        writer.write_str_value("shippingServiceName", self.shipping_service_name)
        writer.write_object_value("totalShippingCost", self.total_shipping_cost)
        writer.write_additional_data_value(self.additional_data)
    

