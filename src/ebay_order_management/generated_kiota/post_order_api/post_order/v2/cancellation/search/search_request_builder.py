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
    from .....models.error import Error

class SearchRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post-order/v2/cancellation/search
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new SearchRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2/cancellation/search{?cancel_id*,creation_date_range_from*,creation_date_range_to*,item_id*,legacy_order_id*,limit*,offset*,role*,sort*,transaction_id*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[SearchRequestBuilderGetQueryParameters]] = None) -> Optional[bytes]:
        """
        Use this method to search for and retrieve one or more order cancellations.  <br/><br/>Specify the search criteria using query parameters.  <br/><br/>The result set is paginated and returned one page at a time. Depending on the values of the <b>limit</b> and <b>offset</b> parameters, the results set (cancellations matching filter criteria) may contain only one page or multiple pages. If the results set has multiple pages, the user will need to make subsequent calls to view additional pages, adjusting the offset value each time.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: bytes
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from .....models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        return await self.request_adapter.send_primitive_async(request_info, "bytes", error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[SearchRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Use this method to search for and retrieve one or more order cancellations.  <br/><br/>Specify the search criteria using query parameters.  <br/><br/>The result set is paginated and returned one page at a time. Depending on the values of the <b>limit</b> and <b>offset</b> parameters, the results set (cancellations matching filter criteria) may contain only one page or multiple pages. If the results set has multiple pages, the user will need to make subsequent calls to view additional pages, adjusting the offset value each time.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/xml, application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> SearchRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: SearchRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return SearchRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class SearchRequestBuilderGetQueryParameters():
        """
        Use this method to search for and retrieve one or more order cancellations.  <br/><br/>Specify the search criteria using query parameters.  <br/><br/>The result set is paginated and returned one page at a time. Depending on the values of the <b>limit</b> and <b>offset</b> parameters, the results set (cancellations matching filter criteria) may contain only one page or multiple pages. If the results set has multiple pages, the user will need to make subsequent calls to view additional pages, adjusting the offset value each time.
        """
        # The unigue identifier of a specific cancellation request. If this query parameter is used, any other query parameters that are included are ignored since the request will only return this specific cancellation request (if it is found).
        cancel_id: Optional[str] = None

        # Use the <b>creation_date_range_from</b> and <b>creation_date_range_to</b> query parameters to retrieve cancellation requests that were created during a specific time range.  <br/><br/>Set <b>creation_date_range_from</b> to the beginning of the time range and set <b>creation_date_range_to</b> to a date that's after the start date. Do not set the start date more than 18 months in the past.  <br/><br/>If you set <b>creation_date_range_from</b> but do not set  <b>creation_date_range_to</b>, the service searches through all cancellation requests created at or after the specified time, and searches forward 90 days from there. <br/><br/>This parameter takes an ISO 8601-formatted date. For example: <br/><code>2015-05-15T03:00:00.000Z</code>.
        creation_date_range_from: Optional[str] = None

        # Use <b>creation_date_range_to</b> in conjunction with the <b>creation_date_range_from</b> query parameter. See <b>creation_date_range_to</b> for details on how to set this parameter. <br/><br/>This parameter takes an ISO 8601-formatted date.
        creation_date_range_to: Optional[str] = None

        # The unique eBay-assigned ID of a listing. If this parameter is used, eBay will search for any cancellation requests filed against this listing. <br/><br/>This parameter is conditionally required if the <b>transaction_id</b> query parameter is used, as both Item ID and Transaction ID values are needed to identify a line item.
        item_id: Optional[str] = None

        # The unique eBay-assigned ID of an order.  If this parameter is used, eBay will search for any cancellation requests filed against this order ID. <p class="tablenote"><b>Note:</b> Note that order ID values change as an order goes from the unpaid to the paid state, and order IDs in both states are supported with this parameter.
        legacy_order_id: Optional[str] = None

        # This parameter specifies the maximum number of order cancellations to return per page of data. If this query parameter is not used, its value defaults to 10 (order cancellations per page)<p><b>Default: </b>10 <br/><b>Maximum:</b> 500 <br/><b>Minimum:</b> 1</p>
        limit: Optional[str] = None

        # This parameter specifies the number of entries to skip in the result set before returning the first item in the paginated response.  <p>Combine <b>offset</b> with the <b>limit</b> query parameter to control how many and which items are returned in the response. For example, if you supply an <b>offset</b> value of <code>0</code> and a <b>limit</b> value of <code>10</code>, the first page of the response will contain the first 10 items from the results set. If the <b>offset</b> value is <code>10</code> and the <b>limit</b> value is <code>20</code>, the first page of the response will contain items 11-30 from the results set.</p> <p><b>Default:</b> 0</p>
        offset: Optional[str] = None

        # Use this query parameter to filter the order cancellation results based on who inititated the order cancellation request. The supported values are <code>BUYER</code> and <code>SELLER</code>, and both value are case-sensitive (e.g. all CAPS are required).  <br/><br/><b>Default:</b> <code>SELLER</code> For implementation help, refer to eBay API documentation at https://developer.ebay.com/api-docs/post-order/post-order/types/zbase:UserRoleFilterEnum
        role: Optional[str] = None

        # This query parameter allows a user to sort cancellation requests in the response by <b>CANCEL_ID</b> or by <b>CANCEL_REQUEST_DATE</b>, in ascending or descending order. One of these two enumeration values must be used as the <b>sort</b> value, and will be preceding by either a <code>+</code> (plus sign) to sort in ascending order, or a <code>-</code> (minus sign) to sort in descending order. <br/><br/>So, to sort in ascending order according to cancellation ID, the following syntax would be used: <code>sort=+CANCEL_ID</code>. To sort in descending order according to cancellation request date, <code>sort=-CANCEL_REQUEST_DATE</code> would be used. For implementation help, refer to eBay API documentation at https://developer.ebay.com/api-docs/post-order/post-order/types/can:CancelSortField
        sort: Optional[str] = None

        # The unique eBay-assigned ID of the line item purchase. If this parameter is used, the <b>item_id</b> query parameter must also be used, as both Item ID and Transaction ID values are needed to identify a line item. If you use <b>transaction_id</b> without also supplying an <b>item_id</b> value, this parameter is ignored.
        transaction_id: Optional[str] = None

    
    @dataclass
    class SearchRequestBuilderGetRequestConfiguration(RequestConfiguration[SearchRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

