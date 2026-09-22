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
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_from_shipping_quote.create_from_shipping_quote_request_builder import Create_from_shipping_quoteRequestBuilder
    from .item.with_shipment_item_request_builder import WithShipmentItemRequestBuilder

class ShipmentRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /shipment
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ShipmentRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/shipment", path_parameters)
    
    def by_shipment_id(self,shipment_id: str) -> WithShipmentItemRequestBuilder:
        """
        Gets an item from the ebay_order_management.generated_kiota.logistics.shipment.item collection
        param shipment_id: This path parameter specifies the unique eBay-assigned identifier of the shipment you want to retrieve.<br><br>The <strong>shipmentId</strong> value is generated and returned by the <a href="/api-docs/sell/logistics/resources/shipment/methods/createFromShippingQuote" target="_blank">createFromShippingQuote</a> method.
        Returns: WithShipmentItemRequestBuilder
        """
        if shipment_id is None:
            raise TypeError("shipment_id cannot be null.")
        from .item.with_shipment_item_request_builder import WithShipmentItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["shipmentId"] = shipment_id
        return WithShipmentItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    @property
    def create_from_shipping_quote(self) -> Create_from_shipping_quoteRequestBuilder:
        """
        The create_from_shipping_quote property
        """
        from .create_from_shipping_quote.create_from_shipping_quote_request_builder import Create_from_shipping_quoteRequestBuilder

        return Create_from_shipping_quoteRequestBuilder(self.request_adapter, self.path_parameters)
    

