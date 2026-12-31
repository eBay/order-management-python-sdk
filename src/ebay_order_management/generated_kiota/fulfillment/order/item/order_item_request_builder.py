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
    from ...models.error_response import ErrorResponse
    from ...models.order import Order
    from .get_field_groups_query_parameter_type import GetFieldGroupsQueryParameterType
    from .issue_refund.issue_refund_request_builder import Issue_refundRequestBuilder
    from .shipping_fulfillment.shipping_fulfillment_request_builder import Shipping_fulfillmentRequestBuilder

class OrderItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /order/{order-id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new OrderItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/order/{order%2Did}{?fieldGroups*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[OrderItemRequestBuilderGetQueryParameters]] = None) -> Optional[Order]:
        """
        Use this method to retrieve the contents of an order based on its unique identifier, <i>orderId</i>. This value is returned in the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> method's <strong>orders.orderId</strong> field when you search for orders by creation date, modification date, or fulfillment status. Include the optional <strong>fieldGroups</strong> query parameter set to <code>TAX_BREAKDOWN</code> to return a breakdown of the taxes and fees. <br><br> The returned <strong>Order</strong> object contains information you can use to create and process fulfillments, including the following: <ul> <li>Information about the buyer and seller</li> <li>Information about the order's line items</li> <li> The plans for packaging, addressing, and shipping the order</li> <li>The status of payment, packaging, addressing, and shipping the order</li> <li>A summary of monetary amounts specific to the order such as pricing, payments, and shipping costs</li> <li>A summary of applied taxes and fees and, optionally, a breakdown of each </li></ul>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Order]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ...models.error_response import ErrorResponse

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorResponse,
            "404": ErrorResponse,
            "500": ErrorResponse,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.order import Order

        return await self.request_adapter.send_async(request_info, Order, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[OrderItemRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Use this method to retrieve the contents of an order based on its unique identifier, <i>orderId</i>. This value is returned in the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> method's <strong>orders.orderId</strong> field when you search for orders by creation date, modification date, or fulfillment status. Include the optional <strong>fieldGroups</strong> query parameter set to <code>TAX_BREAKDOWN</code> to return a breakdown of the taxes and fees. <br><br> The returned <strong>Order</strong> object contains information you can use to create and process fulfillments, including the following: <ul> <li>Information about the buyer and seller</li> <li>Information about the order's line items</li> <li> The plans for packaging, addressing, and shipping the order</li> <li>The status of payment, packaging, addressing, and shipping the order</li> <li>A summary of monetary amounts specific to the order such as pricing, payments, and shipping costs</li> <li>A summary of applied taxes and fees and, optionally, a breakdown of each </li></ul>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> OrderItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: OrderItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return OrderItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def issue_refund(self) -> Issue_refundRequestBuilder:
        """
        The issue_refund property
        """
        from .issue_refund.issue_refund_request_builder import Issue_refundRequestBuilder

        return Issue_refundRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def shipping_fulfillment(self) -> Shipping_fulfillmentRequestBuilder:
        """
        The shipping_fulfillment property
        """
        from .shipping_fulfillment.shipping_fulfillment_request_builder import Shipping_fulfillmentRequestBuilder

        return Shipping_fulfillmentRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class OrderItemRequestBuilderGetQueryParameters():
        """
        Use this method to retrieve the contents of an order based on its unique identifier, <i>orderId</i>. This value is returned in the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> method's <strong>orders.orderId</strong> field when you search for orders by creation date, modification date, or fulfillment status. Include the optional <strong>fieldGroups</strong> query parameter set to <code>TAX_BREAKDOWN</code> to return a breakdown of the taxes and fees. <br><br> The returned <strong>Order</strong> object contains information you can use to create and process fulfillments, including the following: <ul> <li>Information about the buyer and seller</li> <li>Information about the order's line items</li> <li> The plans for packaging, addressing, and shipping the order</li> <li>The status of payment, packaging, addressing, and shipping the order</li> <li>A summary of monetary amounts specific to the order such as pricing, payments, and shipping costs</li> <li>A summary of applied taxes and fees and, optionally, a breakdown of each </li></ul>
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "field_groups":
                return "fieldGroups"
            return original_name
        
        # This parameter lets you control what is returned in the response.<br><br><span class="tablenote"><strong>Note:</strong> The only presently supported value is <code>TAX_BREAKDOWN</code>. This field group adds additional fields to the response that return a breakdown of taxes and fees.</span>
        field_groups: Optional[GetFieldGroupsQueryParameterType] = None

    
    @dataclass
    class OrderItemRequestBuilderGetRequestConfiguration(RequestConfiguration[OrderItemRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

