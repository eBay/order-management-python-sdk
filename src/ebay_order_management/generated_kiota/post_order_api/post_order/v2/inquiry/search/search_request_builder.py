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
    from .....models.inquiry_search_response import InquirySearchResponse

class SearchRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post-order/v2/inquiry/search
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new SearchRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2/inquiry/search{?fieldgroups*,inquiry_creation_date_range_from*,inquiry_creation_date_range_to*,inquiry_status*,item_id*,limit*,offset*,order_id*,sort*,transaction_id*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[SearchRequestBuilderGetQueryParameters]] = None) -> Optional[InquirySearchResponse]:
        """
        This method is used to search for INR inquiries using multiple filter types.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Inquiries that have been escalated to cases are excluded from <b>searchInquiries</b> results. Use <a href="/devzone/post-order/post-order_v2_casemanagement-caseId__get.html">getCase</a> to locate the escalated case and the other <b>Post-Order Case Management Calls</b> to manage escalated items. The <a href="/devzone/post-order/post-order_v2_inquiry-inquiryId__get.html">getInquiry</a> endpoint may still return the original inquiry for historical context.</span></p><br>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[InquirySearchResponse]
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
        from .....models.inquiry_search_response import InquirySearchResponse

        return await self.request_adapter.send_async(request_info, InquirySearchResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[SearchRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method is used to search for INR inquiries using multiple filter types.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Inquiries that have been escalated to cases are excluded from <b>searchInquiries</b> results. Use <a href="/devzone/post-order/post-order_v2_casemanagement-caseId__get.html">getCase</a> to locate the escalated case and the other <b>Post-Order Case Management Calls</b> to manage escalated items. The <a href="/devzone/post-order/post-order_v2_inquiry-inquiryId__get.html">getInquiry</a> endpoint may still return the original inquiry for historical context.</span></p><br>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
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
        This method is used to search for INR inquiries using multiple filter types.<br><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Inquiries that have been escalated to cases are excluded from <b>searchInquiries</b> results. Use <a href="/devzone/post-order/post-order_v2_casemanagement-caseId__get.html">getCase</a> to locate the escalated case and the other <b>Post-Order Case Management Calls</b> to manage escalated items. The <a href="/devzone/post-order/post-order_v2_inquiry-inquiryId__get.html">getInquiry</a> endpoint may still return the original inquiry for historical context.</span></p><br>
        """
        # In the future, the <b>fieldgroups</b> query parameter may be used in the request to control the amount of detail that is returned in the response, but for now, the scope of the response will be the same even if this query parameter is used and set to <code>DEFAULT</code>, which is the only supported value. For implementation help, refer to eBay API documentation at https://developer.ebay.com/api-docs/post-order/post-order/types/res:InquirySearchFieldGroupEnum
        fieldgroups: Optional[str] = None

        # The <b>inquiry_creation_date_range_from</b> and <b>inquiry_creation_date_range_to</b> query parameters are used if the user wants to retrieve inquiries that were created during a specific time range. The starting date range is input into the <b>inquiry_creation_date_range_from</b> query parameter. The <b>inquiry_creation_date_range_from</b> date must be older than the <b>inquiry_creation_date_range_to</b> date, and it cannot be set back more than 18 months in the past. If the <b>inquiry_creation_date_range_from</b> query parameter is used, but the <b>inquiry_creation_date_range_to</b> query parameter is not used, the method will look for all inquiries created at or after this date/time, going forward 90 days from this date. The ISO-8601 date format should be used for this query parameter. Here's a sample of that format: <code>2015-05-15T03:52:39.000Z</code>.
        inquiry_creation_date_range_from: Optional[str] = None

        # The <b>inquiry_creation_date_range_from</b> and <b>inquiry_creation_date_range_to</b> query parameters are used if the user wants to retrieve inquiries that were created during a specific time range. The ending date range is input into the <b>inquiry_creation_date_range_to</b> query parameter. The <b>inquiry_creation_date_range_to</b> date must be more recent than the <b>inquiry_creation_date_range_from</b> date. If the <b>inquiry_creation_date_range_from</b> query parameter is used, but the <b>inquiry_creation_date_range_to</b> query parameter is not used, the method will look for all inquiries created at or after the <b>inquiry_creation_date_range_from</b> value, going forward 90 days from this date. The ISO-8601 date format should be used for this query parameter. Here's a sample of that format: <code>2015-05-15T03:52:39.000Z</code>.
        inquiry_creation_date_range_to: Optional[str] = None

        # This query parameter is used if the user wants to search for INR inquiries in a specific state. One of the enumeration values defined in the <a href="/devzone/post-order/types/InquirySearchFieldGroupEnum.html">InquirySearchFieldGroupEnum</a> type definition must be used in this query parameter. For implementation help, refer to eBay API documentation at https://developer.ebay.com/api-docs/post-order/post-order/types/res:InquiryStatusFilter
        inquiry_status: Optional[str] = None

        # The unique eBay-assigned ID of a listing. If this parameter is used, eBay will search for any INR inquiries filed against this listing. <br/><br/>This parameter is conditionally required if the <b>transaction_id</b> query parameter is used, as both Item ID and Transaction ID values are needed to identify a line item.
        item_id: Optional[str] = None

        # This parameter specifies the maximum number of INR inquiries to display per page of data. If this query parameter is not used, its value defaults to 25 (inquiries per page). <br/><br/><b>Min value</b>: 1<br/><b>Max value</b>: 200<br/><b>Default value</b>: 25
        limit: Optional[str] = None

        # This parameter specifies the number of entries to skip in the result set before returning the first item in the paginated response. A 0-based index is used, so page '1' of results is returned if <code>0</code> is set in this field or if this query parameter is omitted. Specify a positive value equal to or lower than the number of pages available (which you determine by examining the results in the <b>paginationOutput</b> container of your initial call).<br/><br/>Combine <b>offset</b> with the <b>limit</b> query parameter to control how many and which items are returned in the response.<br/><br/><b>Min value</b>: 0<br/><b>Default value</b>: 0
        offset: Optional[str] = None

        # The unique ID of an order. An <b>order_id</b> value is provided as a query parameter if the user wants to see if an inquiry was filed against one or more order line items in the order specified in this field.  <br/><br/><span class="tablenote"> <b>Note:</b> The order ID value changes as an order goes from the unpaid to the paid state.</span>
        order_id: Optional[str] = None

        # This query parameter is used if you want to control whether INR inquiries are retrieved in descending order (most recent inquiries returned at top of the response) or ascending order (oldest inquiries returned at top of the response). If this query parameter is used, either <code>Descending</code> or <code>Ascending</code> must be used as the value.<br/><br/><code>Descending</code> is the default value, so this query parameter is more useful if you want to sort inquiries in ascending order.<br/><br/><b>Default</b>: Descending 
        sort: Optional[str] = None

        # The unique eBay-assigned ID of the line item purchase. If this parameter is used, the <b>item_id</b> query parameter must also be used, as both Item ID and Transaction ID values are needed to identify a line item. If you use <b>transaction_id</b> without also supplying an <b>item_id</b> value, this parameter is ignored.
        transaction_id: Optional[str] = None

    
    @dataclass
    class SearchRequestBuilderGetRequestConfiguration(RequestConfiguration[SearchRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

