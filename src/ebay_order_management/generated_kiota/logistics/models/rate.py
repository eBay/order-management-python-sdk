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
    from .pickup_slot import PickupSlot
    from .pickup_type_enum import PickupTypeEnum
    from .rate_recommendation_enum import RateRecommendationEnum

@dataclass
class Rate(AdditionalDataHolder, Parsable):
    """
    This complex type contains live quote information about a shipping service that's available for a given shipping quote request, including the shipping carrier and service, delivery window, shipping cost, and additional shipping options.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Contains service and pricing information for one or more shipping options that are offered by the carrier and can be purchased in addition to the base shipping service provided by this rate. Shipping options can include items such as <code>INSURANCE</code> and <code>SIGNATURE</code>.
    additional_options: Optional[list[AdditionalOption]] = None
    # A live quote for the cost that the carrier (identified by <strong>shippingCarrierCode</strong>) is charging for the shipping service being offered (identified by <strong>shippingServiceCode</strong>), excluding any additional shipping options.
    base_shipping_cost: Optional[Amount] = None
    # The name of the time zone region, as defined in the <a href="http://www.iana.org/time-zones "  target="_blank">IANA Time Zone Database</a>, to which the package is being shipped.  <br><br>Delivery dates are calculated relative to this time zone.  <br><br><span class="tablenote"><strong>Note:</strong> This is different from a Coordinated Universal Time (UTC) offset. For example, the <i>America/Los_Angeles</i> time zone identifies a region with the UTC standard time offset of <code>-08:00</code>, but so do several other time zones, including <i>America/Tijuana</i>,<i>America/Dawson</i>, and <i>Pacific/Pitcairn</i>.</span>
    destination_time_zone: Optional[str] = None
    # The latest stated date and time the shipment will be delivered at this rate.  <br><br>The time stamp is formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org" target="_blank">ISO 8601</a> string, which is based on the 24-hour Coordinated Universal Time (UTC) clock.  <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2018-08-20T07:09:00.000Z</code>
    max_estimated_delivery_date: Optional[str] = None
    # The estimated earliest date and time the shipment will be delivered at this rate. The time stamp is formatted as an ISO 8601 UTC string.
    min_estimated_delivery_date: Optional[str] = None
    # A list of pickup networks compatible with the shipping service.
    pickup_networks: Optional[list[str]] = None
    # A list of available pickup slots for the package.
    pickup_slots: Optional[list[PickupSlot]] = None
    # The type of pickup or drop-off service associated with the <strong>pickupSlots</strong> time frames.
    pickup_type: Optional[PickupTypeEnum] = None
    # The unique eBay-assigned ID for this shipping rate.
    rate_id: Optional[str] = None
    # A list of reasons this rate is recommended. Available values are: <ul> <li><code>BUYER_CHOSEN</code> &mdash; The rate meets or exceeds the requirements of the buyer's preferred shipping option.</li> <li><code>CHEAPEST_ON_TIME</code> &mdash; The rate is the cheapest rate available that will provide delivery within the seller's time frame commitment.</li>  <li><code>EBAY_PLUS_OK</code> &mdash; The rate complies with the shipping requirements of the eBay Plus program.</li> <li><code>FASTEST_ON_TIME</code> &mdash; The rate has the fastest shipping time, and will provide delivery within the seller's time frame commitment.</li> <li><code>GUARANTEED_DELIVERY_OK</code> &mdash; The rate complies with the shipping requirements of the eBay Guaranteed Delivery program.</li></ul>
    rate_recommendation: Optional[list[RateRecommendationEnum]] = None
    # The code name of the shipping carrier who will provide the service identified by <strong>shippingServiceCode</strong>.
    shipping_carrier_code: Optional[str] = None
    # The common name of the shipping carrier.
    shipping_carrier_name: Optional[str] = None
    # The code name of the shipping service to be provided by the carrier identified by <strong>shippingCarrierCode</strong>.
    shipping_service_code: Optional[str] = None
    # The common name of the shipping service.
    shipping_service_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Rate:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Rate
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Rate()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .additional_option import AdditionalOption
        from .amount import Amount
        from .pickup_slot import PickupSlot
        from .pickup_type_enum import PickupTypeEnum
        from .rate_recommendation_enum import RateRecommendationEnum

        from .additional_option import AdditionalOption
        from .amount import Amount
        from .pickup_slot import PickupSlot
        from .pickup_type_enum import PickupTypeEnum
        from .rate_recommendation_enum import RateRecommendationEnum

        fields: dict[str, Callable[[Any], None]] = {
            "additionalOptions": lambda n : setattr(self, 'additional_options', n.get_collection_of_object_values(AdditionalOption)),
            "baseShippingCost": lambda n : setattr(self, 'base_shipping_cost', n.get_object_value(Amount)),
            "destinationTimeZone": lambda n : setattr(self, 'destination_time_zone', n.get_str_value()),
            "maxEstimatedDeliveryDate": lambda n : setattr(self, 'max_estimated_delivery_date', n.get_str_value()),
            "minEstimatedDeliveryDate": lambda n : setattr(self, 'min_estimated_delivery_date', n.get_str_value()),
            "pickupNetworks": lambda n : setattr(self, 'pickup_networks', n.get_collection_of_primitive_values(str)),
            "pickupSlots": lambda n : setattr(self, 'pickup_slots', n.get_collection_of_object_values(PickupSlot)),
            "pickupType": lambda n : setattr(self, 'pickup_type', n.get_enum_value(PickupTypeEnum)),
            "rateId": lambda n : setattr(self, 'rate_id', n.get_str_value()),
            "rateRecommendation": lambda n : setattr(self, 'rate_recommendation', n.get_collection_of_enum_values(RateRecommendationEnum)),
            "shippingCarrierCode": lambda n : setattr(self, 'shipping_carrier_code', n.get_str_value()),
            "shippingCarrierName": lambda n : setattr(self, 'shipping_carrier_name', n.get_str_value()),
            "shippingServiceCode": lambda n : setattr(self, 'shipping_service_code', n.get_str_value()),
            "shippingServiceName": lambda n : setattr(self, 'shipping_service_name', n.get_str_value()),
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
        writer.write_collection_of_object_values("pickupSlots", self.pickup_slots)
        writer.write_enum_value("pickupType", self.pickup_type)
        writer.write_str_value("rateId", self.rate_id)
        writer.write_collection_of_enum_values("rateRecommendation", self.rate_recommendation)
        writer.write_str_value("shippingCarrierCode", self.shipping_carrier_code)
        writer.write_str_value("shippingCarrierName", self.shipping_carrier_name)
        writer.write_str_value("shippingServiceCode", self.shipping_service_code)
        writer.write_str_value("shippingServiceName", self.shipping_service_name)
        writer.write_additional_data_value(self.additional_data)
    

