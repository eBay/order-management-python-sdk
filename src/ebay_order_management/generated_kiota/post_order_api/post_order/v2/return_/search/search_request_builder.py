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
    Builds and executes requests for operations under /post-order/v2/return/search
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new SearchRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2/return/search{?creation_date_range_from*,creation_date_range_to*,item_id*,limit*,offset*,order_id*,return_id*,return_state*,role*,sort*,states*,transaction_id*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[SearchRequestBuilderGetQueryParameters]] = None) -> Optional[bytes]:
        """
        Use this method to retrieve the details on one or more  return requests, or a summary of return requests per user. This method supports several filters, supplied as query parameters, that allow you to restrict results by date, return status, return type, or by listing. If you use more than one filter type in the request, Boolean AND logic is applied to the results set. Boolean OR logic is used for conditions within a filter.<br>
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
        Use this method to retrieve the details on one or more  return requests, or a summary of return requests per user. This method supports several filters, supplied as query parameters, that allow you to restrict results by date, return status, return type, or by listing. If you use more than one filter type in the request, Boolean AND logic is applied to the results set. Boolean OR logic is used for conditions within a filter.<br>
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
        Use this method to retrieve the details on one or more  return requests, or a summary of return requests per user. This method supports several filters, supplied as query parameters, that allow you to restrict results by date, return status, return type, or by listing. If you use more than one filter type in the request, Boolean AND logic is applied to the results set. Boolean OR logic is used for conditions within a filter.<br>
        """
        # Specify the <b>creation_date_range_from</b> and <b>creation_date_range_to</b> query parameters if you want to retrieve return requests that were created during a specific period of time.  <br/><br/>Specify the starting date for your date range using the <b>creation_date_range_from</b> parameter. The date specified must be older than the <b>creation_date_range_to</b> timestamp and it cannot be set to more than 18 months in the past. If you specify a <b>creation_date_range_from</b> value, but do not specify a <b>creation_date_range_to</b> value, the method returns all return requests created at or after the specified timestamp and goes forward for the following 90 days. Use an ISO-8601 date format to specify the timestamp. For example: <code>2021-05-15T03:52:39.000Z</code>.
        creation_date_range_from: Optional[str] = None

        # Specify the <b>creation_date_range_from</b> and <b>creation_date_range_to</b> query parameters if you want to retrieve return requests that were created during a specific period of time.  <br/><br/>Specify the ending date for your date range using the <b>creation_date_range_to</b> parameter. The date specified must be more recent than the <b>creation_date_range_from</b>. If you specify a <b>creation_date_range_to</b> value, but do not specify a <b>creation_date_range_from</b>, the method returns all return requests created at or before the specified timestamp, goes backwards for the preceding 90 days. Use an ISO-8601 date format to specify the timestamp. For example: <code>2021-07-15T03:52:39.000Z</code>.
        creation_date_range_to: Optional[str] = None

        # The unique eBay-assigned ID of a listing. If this parameter is used, eBay will search for any return requests filed against this listing. <br/><br/>This parameter is conditionally required if the <b>transaction_id</b> query parameter is used, as both Item ID and Transaction ID values are needed to identify a line item.
        item_id: Optional[str] = None

        # This parameter specifies the maximum number of return requests to display per page of data. If this query parameter is not used, its value defaults to 25 (return requests per page). <br/><br/><b>Min value</b>: 1<br/><b>Max value</b>: 200<br/><b>Default value</b>: 25
        limit: Optional[str] = None

        # This parameter specifies the number of entries to skip in the result set before returning the first item in the paginated response. A 0-based index is used, so page '1' of results is returned if <code>0</code> is set in this field or if this query parameter is omitted. Specify a positive value equal to or lower than the number of pages available (which you determine by examining the results in the <b>paginationOutput</b> container of your initial call).<br/><br/>Combine <b>offset</b> with the <b>limit</b> query parameter to control how many and which items are returned in the response.<br/><br/><b>Min value</b>: 0<br/><b>Default value</b>: 0
        offset: Optional[str] = None

        # The unique ID of an order. An <b>order_id</b> value is provided as a query parameter if the user wants to see if a return request was filed against one or more order line items in the order specified in this field.  <br/><br/><span class="tablenote"> <b>Note:</b> The order ID value changes as an order goes from the unpaid to the paid state.</span>
        order_id: Optional[str] = None

        # The unigue identifier of a specific return request. If this query parameter is used, any other query parameters that are included are ignored since the request will only return this specific return request (if it is found).
        return_id: Optional[str] = None

        # This query parameter is used if the user wants to search for return requests in a specific return state classification, such as all open requests, or return requests where the seller's response is currently due. One of the enumeration values defined in the <a href="/devzone/post-order/types/ReturnCountFilterEnum.html">ReturnCountFilterEnum</a> type definition must be used in this query parameter.
        return_state: Optional[str] = None

        # Use this query parameter to get return actions that were initiated by either the buyer or the seller. The supported values are <code>BUYER</code> and <code>SELLER</code>, and both value are case-sensitive (e.g. all CAPS are required).
        role: Optional[str] = None

        # This query parameter allows a user to sort cancellation requests in the response by <code>ACTUAL_AMOUNT</code>, <code>BUYER_LOGIN_NAME</code>, <code>ESTIMATED_AMOUNT</code>, <code>FILING_DATE</code>, <code>REASON</code>, <code>REFUND_DUE_DATE</code>, <code>RETURN_ID</code>, or <code>STATUS</code> in ascending or descending order. One of these enumeration values must be used as the <b>sort</b> value, and will be preceding by either a <code>+</code> (plus sign) to sort in ascending order, or a <code>-</code> (minus sign) to sort in descending order. <br/><br/>So, to sort in ascending order according to the actual refund amount, the following syntax would be used: <code>sort=+ACTUAL_AMOUNT</code>. To sort in descending order according to return creation date, <code>sort=-FILING_DATE</code> would be used. For implementation help, refer to eBay API documentation at https://developer.ebay.com/api-docs/post-order/post-order/types/ret:ReturnSortField
        sort: Optional[str] = None

        # This query parameter is used if the user wants to search for return requests in a specific state in the return process. One of the enumeration values defined in the <a href="/devzone/post-order/types/ReturnStateEnum.html">ReturnStateEnum</a> type definition must be used in this query parameter. For implementation help, refer to eBay API documentation at https://developer.ebay.com/api-docs/post-order/post-order/types/ret:ReturnStateEnum
        states: Optional[str] = None

        # The unique eBay-assigned ID of the line item purchase. If this parameter is used, the <b>item_id</b> query parameter must also be used, as both Item ID and Transaction ID values are needed to identify a line item. If you use <b>transaction_id</b> without also supplying an <b>item_id</b> value, this parameter is ignored.
        transaction_id: Optional[str] = None

    
    @dataclass
    class SearchRequestBuilderGetRequestConfiguration(RequestConfiguration[SearchRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

