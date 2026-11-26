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
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ....models.error_response import ErrorResponse
    from ....models.shipping_fulfillment_details import ShippingFulfillmentDetails
    from ....models.shipping_fulfillment_paged_collection import ShippingFulfillmentPagedCollection
    from .create_additional.create_additional_request_builder import Create_additionalRequestBuilder
    from .item.with_fulfillment_item_request_builder import WithFulfillmentItemRequestBuilder
    from .shipping_fulfillment_post_response import Shipping_fulfillmentPostResponse

class Shipping_fulfillmentRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /order/{order-id}/shipping_fulfillment
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Shipping_fulfillmentRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/order/{order%2Did}/shipping_fulfillment", path_parameters)
    
    def by_fulfillment_id(self,fulfillment_id: str) -> WithFulfillmentItemRequestBuilder:
        """
        Gets an item from the ebay_order_management.generated_kiota.fulfillment.order.item.shipping_fulfillment.item collection
        param fulfillment_id: This path parameter is used to specify the unique identifier of the shipping fulfillment being retrieved.<br><br>Use the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-getshippingfulfillments" target="_blank">getShippingFulfillments</a> method to retrieve fulfillment IDs.
        Returns: WithFulfillmentItemRequestBuilder
        """
        if fulfillment_id is None:
            raise TypeError("fulfillment_id cannot be null.")
        from .item.with_fulfillment_item_request_builder import WithFulfillmentItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["fulfillmentId"] = fulfillment_id
        return WithFulfillmentItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[ShippingFulfillmentPagedCollection]:
        """
        Use this call to retrieve the contents of all fulfillments currently defined for a specified order based on the order's unique identifier, <strong>orderId</strong>. This value is returned in the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> call's <strong>members.orderId</strong> field when you search for orders by creation date or shipment status.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ShippingFulfillmentPagedCollection]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ....models.error_response import ErrorResponse

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorResponse,
            "500": ErrorResponse,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ....models.shipping_fulfillment_paged_collection import ShippingFulfillmentPagedCollection

        return await self.request_adapter.send_async(request_info, ShippingFulfillmentPagedCollection, error_mapping)
    
    async def post(self,body: ShippingFulfillmentDetails, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[Shipping_fulfillmentPostResponse]:
        """
        This method is used by sellers to create a shipping fulfillment for an order.<p>When you group an order's line items into one or more packages, each package requires a corresponding plan for handling, addressing, and shipping; this is shipping fulfillment. For each package, execute this call once to generate the shipping fulfillment associated with that package.</p><p>Use this method when an order is shipped in a single package, or to create multiple packages for the same order, as long as each package contains different line items from that order. Each call creates one shipping fulfillment for the specified order line items and associates that package with its tracking information.</p><p>Before using this method, determine which line items are included in the package. If the package has already shipped, you should provide the date of shipment in the request. If no shipment date is provided, the current date and time is used.</p><p>If the same line item under an order must be shipped across multiple packages, use the <b>createAdditionalShippingFulfillment</b> method for the additional package shipments. That method is intended primarily to support that use case.</p><p>This method can also be used to provide proof of delivery for contested payment disputes. To do so, create a shipping fulfillment and provide shipment tracking information for all line items involved in the dispute. eBay will then pick up this information for the dispute directly.</p>
        param body: fulfillment payload
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Shipping_fulfillmentPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ....models.error_response import ErrorResponse

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorResponse,
            "409": ErrorResponse,
            "500": ErrorResponse,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .shipping_fulfillment_post_response import Shipping_fulfillmentPostResponse

        return await self.request_adapter.send_async(request_info, Shipping_fulfillmentPostResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Use this call to retrieve the contents of all fulfillments currently defined for a specified order based on the order's unique identifier, <strong>orderId</strong>. This value is returned in the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> call's <strong>members.orderId</strong> field when you search for orders by creation date or shipment status.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: ShippingFulfillmentDetails, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method is used by sellers to create a shipping fulfillment for an order.<p>When you group an order's line items into one or more packages, each package requires a corresponding plan for handling, addressing, and shipping; this is shipping fulfillment. For each package, execute this call once to generate the shipping fulfillment associated with that package.</p><p>Use this method when an order is shipped in a single package, or to create multiple packages for the same order, as long as each package contains different line items from that order. Each call creates one shipping fulfillment for the specified order line items and associates that package with its tracking information.</p><p>Before using this method, determine which line items are included in the package. If the package has already shipped, you should provide the date of shipment in the request. If no shipment date is provided, the current date and time is used.</p><p>If the same line item under an order must be shipped across multiple packages, use the <b>createAdditionalShippingFulfillment</b> method for the additional package shipments. That method is intended primarily to support that use case.</p><p>This method can also be used to provide proof of delivery for contested payment disputes. To do so, create a shipping fulfillment and provide shipment tracking information for all line items involved in the dispute. eBay will then pick up this information for the dispute directly.</p>
        param body: fulfillment payload
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> Shipping_fulfillmentRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Shipping_fulfillmentRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Shipping_fulfillmentRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def create_additional(self) -> Create_additionalRequestBuilder:
        """
        The create_additional property
        """
        from .create_additional.create_additional_request_builder import Create_additionalRequestBuilder

        return Create_additionalRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class Shipping_fulfillmentRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class Shipping_fulfillmentRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

