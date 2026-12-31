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
    from ..models.error_response import ErrorResponse
    from ..models.order_search_paged_collection import OrderSearchPagedCollection
    from .get_field_groups_query_parameter_type import GetFieldGroupsQueryParameterType
    from .item.order_item_request_builder import OrderItemRequestBuilder

class OrderRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /order
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new OrderRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/order{?fieldGroups*,filter*,limit*,offset*,orderIds*}", path_parameters)
    
    def by_order_id(self,order_id: str) -> OrderItemRequestBuilder:
        """
        Gets an item from the ebay_order_management.generated_kiota.fulfillment.order.item collection
        param order_id: This path parameter is used to specify the unique identifier of the order being retrieved.<br><br> Use the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> method to retrieve order IDs. Order ID values are also shown in My eBay/Seller Hub.<br><br><span class="tablenote"><strong>Note:</strong> <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> can return orders up to two years old. Do not provide the <strong>orderId</strong> for an order created more than two years in the past.</span>
        Returns: OrderItemRequestBuilder
        """
        if order_id is None:
            raise TypeError("order_id cannot be null.")
        from .item.order_item_request_builder import OrderItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["order%2Did"] = order_id
        return OrderItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[OrderRequestBuilderGetQueryParameters]] = None) -> Optional[OrderSearchPagedCollection]:
        """
        Use this method to search for and retrieve one or more orders based on their creation date, last modification date, or fulfillment status using the <strong>filter</strong> parameter. You can alternatively specify a list of orders using the <strong>orderIds</strong> parameter. Include the optional <strong>fieldGroups</strong> query parameter set to <code>TAX_BREAKDOWN</code> to return a breakdown of the taxes and fees. By default, when no filters are used this method returns all orders created within the last 90 days. <br><br> The returned <strong>Order</strong> objects contain information you can use to create and process fulfillments, including: <ul> <li>Information about the buyer and seller</li> <li>Information about the order's line items</li> <li>The plans for packaging, addressing and shipping the order</li> <li>The status of payment, packaging, addressing, and shipping the order</li> <li>A summary of monetary amounts specific to the order such as pricing, payments, and shipping costs</li> <li>A summary of applied taxes and fees, and optionally a breakdown of each </li></ul> <br> <span class="tablenote"><strong>Important:</strong> In this method, the <strong>cancelStatus.cancelRequests</strong> array is returned but is always empty. Use the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorder" target="_blank">getOrder</a> method instead, which returns this array fully populated with information about any cancellation requests.</span>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[OrderSearchPagedCollection]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error_response import ErrorResponse

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorResponse,
            "500": ErrorResponse,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.order_search_paged_collection import OrderSearchPagedCollection

        return await self.request_adapter.send_async(request_info, OrderSearchPagedCollection, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[OrderRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Use this method to search for and retrieve one or more orders based on their creation date, last modification date, or fulfillment status using the <strong>filter</strong> parameter. You can alternatively specify a list of orders using the <strong>orderIds</strong> parameter. Include the optional <strong>fieldGroups</strong> query parameter set to <code>TAX_BREAKDOWN</code> to return a breakdown of the taxes and fees. By default, when no filters are used this method returns all orders created within the last 90 days. <br><br> The returned <strong>Order</strong> objects contain information you can use to create and process fulfillments, including: <ul> <li>Information about the buyer and seller</li> <li>Information about the order's line items</li> <li>The plans for packaging, addressing and shipping the order</li> <li>The status of payment, packaging, addressing, and shipping the order</li> <li>A summary of monetary amounts specific to the order such as pricing, payments, and shipping costs</li> <li>A summary of applied taxes and fees, and optionally a breakdown of each </li></ul> <br> <span class="tablenote"><strong>Important:</strong> In this method, the <strong>cancelStatus.cancelRequests</strong> array is returned but is always empty. Use the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorder" target="_blank">getOrder</a> method instead, which returns this array fully populated with information about any cancellation requests.</span>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> OrderRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: OrderRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return OrderRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class OrderRequestBuilderGetQueryParameters():
        """
        Use this method to search for and retrieve one or more orders based on their creation date, last modification date, or fulfillment status using the <strong>filter</strong> parameter. You can alternatively specify a list of orders using the <strong>orderIds</strong> parameter. Include the optional <strong>fieldGroups</strong> query parameter set to <code>TAX_BREAKDOWN</code> to return a breakdown of the taxes and fees. By default, when no filters are used this method returns all orders created within the last 90 days. <br><br> The returned <strong>Order</strong> objects contain information you can use to create and process fulfillments, including: <ul> <li>Information about the buyer and seller</li> <li>Information about the order's line items</li> <li>The plans for packaging, addressing and shipping the order</li> <li>The status of payment, packaging, addressing, and shipping the order</li> <li>A summary of monetary amounts specific to the order such as pricing, payments, and shipping costs</li> <li>A summary of applied taxes and fees, and optionally a breakdown of each </li></ul> <br> <span class="tablenote"><strong>Important:</strong> In this method, the <strong>cancelStatus.cancelRequests</strong> array is returned but is always empty. Use the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorder" target="_blank">getOrder</a> method instead, which returns this array fully populated with information about any cancellation requests.</span>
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
            if original_name == "order_ids":
                return "orderIds"
            if original_name == "filter":
                return "filter"
            if original_name == "limit":
                return "limit"
            if original_name == "offset":
                return "offset"
            return original_name
        
        # This parameter lets you control what is returned in the response.<br><br><span class="tablenote"><strong>Note:</strong> The only presently supported value is <code>TAX_BREAKDOWN</code>. This field group adds additional fields to the response that return a breakdown of taxes and fees.</span>
        field_groups: Optional[GetFieldGroupsQueryParameterType] = None

        # One or more comma-separated criteria for narrowing down the collection of orders returned by this method. These criteria correspond to specific fields in the response payload. Multiple filter criteria combine to further restrict the results. <br><br><span class="tablenote"><strong>Note:</strong> <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> can return orders up to two years old. Do not set the <code>creationdate</code> filter to a date beyond two years in the past.</span><br><span class="tablenote"><strong>Note:</strong> If the <strong>orderIds</strong> parameter is included in the request, the <strong>filter</strong> parameter will be ignored.</span><br>The available criteria are as follows: <dl> <dt><code><strong>creationdate</strong></code></dt> <dd>The time period during which qualifying orders were created (the <strong>orders.creationDate</strong> field). In the URI, this is expressed as a starting timestamp, with or without an ending timestamp (in brackets). The timestamps are in <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. For example: <ul> <li><code>creationdate:[2016-02-21T08:25:43.511Z..]</code> identifies orders created on or after the given timestamp.</li> <li><code>creationdate:[2016-02-21T08:25:43.511Z..2016-04-21T08:25:43.511Z]</code> identifies orders created between the given timestamps, inclusive.</li> </ul> </dd> <dt><code><strong>lastmodifieddate</strong></code></dt> <dd>The time period during which qualifying orders were last modified (the <strong>orders.modifiedDate</strong> field).  In the URI, this is expressed as a starting timestamp, with or without an ending timestamp (in brackets). The timestamps are in <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> format, which uses the 24-hour Universal Coordinated Time (UTC) clock. For example: <ul> <li><code>lastmodifieddate:[2016-05-15T08:25:43.511Z..]</code> identifies orders modified on or after the given timestamp.</li> <li><code>lastmodifieddate:[2016-05-15T08:25:43.511Z..2016-05-31T08:25:43.511Z]</code> identifies orders modified between the given timestamps, inclusive.</li> </ul> <span class="tablenote"><strong>Note:</strong> If <strong>creationdate</strong> and <strong>lastmodifieddate</strong> are both included, only <strong>creationdate</strong> is used.</span> <br></dd> <dt><code><strong>orderfulfillmentstatus</strong></code></dt> <dd>The degree to which qualifying orders have been shipped (the <strong>orders.orderFulfillmentStatus</strong> field). In the URI, this is expressed as one of the following value combinations: <ul> <li><code>orderfulfillmentstatus:{NOT_STARTED|IN_PROGRESS}</code> specifies orders for which no shipping fulfillments have been started, plus orders for which at least one shipping fulfillment has been started but not completed.</li> <li><code>orderfulfillmentstatus:{FULFILLED|IN_PROGRESS}</code> specifies orders for which all shipping fulfillments have been completed, plus orders for which at least one shipping fulfillment has been started but not completed.</li> </ul> <span class="tablenote"><strong>Note:</strong> The values <code>NOT_STARTED</code>, <code>IN_PROGRESS</code>, and <code>FULFILLED</code> can be used in various combinations, but only the combinations shown here are currently supported.</span> </dd> </dl> Here is an example of a <strong>getOrders</strong> method using all of these filters: <br> <pre>GET https://api.ebay.com/sell/v1/order?<br>filter=<strong>creationdate</strong>:%5B2016-03-21T08:25:43.511Z..2016-04-21T08:25:43.511Z%5D,<br><strong>lastmodifieddate</strong>:%5B2016-05-15T08:25:43.511Z..%5D,<br><strong>orderfulfillmentstatus</strong>:%7BNOT_STARTED%7CIN_PROGRESS%7D</pre> <span class="tablenote"><strong>Note:</strong> This method requires that certain special characters in the URI query string be percent-encoded: <br> &nbsp;&nbsp;&nbsp;&nbsp;<code>[</code> = <code>%5B</code> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>]</code> = <code>%5D</code> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>{</code> = <code>%7B</code> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>|</code> = <code>%7C</code> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>}</code> = <code>%7D</code> <br> This query filter example uses these codes.</span>
        filter: Optional[str] = None

        # The number of orders to return per page of the result set. Use this parameter in conjunction with the <strong>offset</strong> parameter to control the pagination of the output. <br><br>For example, if <strong>offset</strong> is set to <code>10</code> and <strong>limit</strong> is set to <code>10</code>, the method retrieves orders 11 through 20 from the result set. <br><br> If a limit is not set, the <strong>limit</strong> defaults to 50 and returns up to 50 orders. If a requested limit is more than 200, the method fails and returns an error.<br ><br> <span class="tablenote"><strong>Note:</strong> This feature employs a zero-based list, where the first item in the list has an offset of <code>0</code>. If the <strong>orderIds</strong> parameter is included in the request, this parameter will be ignored.</span> <br> <strong>Maximum:</strong> <code>200</code> <br> <strong>Default:</strong> <code>50</code>
        limit: Optional[str] = None

        # Specifies the number of orders to skip in the result set before returning the first order in the paginated response.  <p>Combine <strong>offset</strong> with the <strong>limit</strong> query parameter to control the items returned in the response. For example, if you supply an <strong>offset</strong> of <code>0</code> and a <strong>limit</strong> of <code>10</code>, the first page of the response contains the first 10 items from the complete list of items retrieved by the method. If <strong>offset</strong> is <code>10</code> and <strong>limit</strong> is <code>20</code>, the first page of the response contains items 11-30 from the complete result set.</p> <p><strong>Default:</strong> 0</p>
        offset: Optional[str] = None

        # A comma-separated list of the unique identifiers of the orders to retrieve (maximum 50). If one or more order ID values are specified through the <strong>orderIds</strong> query parameter, all other query parameters will be ignored.<br><br><span class="tablenote"><strong>Note:</strong> <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> can return orders up to two years old. Do not provide the <strong>orderId</strong> for an order created more than two years in the past.</span>
        order_ids: Optional[str] = None

    
    @dataclass
    class OrderRequestBuilderGetRequestConfiguration(RequestConfiguration[OrderRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

