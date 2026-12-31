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
    from ..models.dispute_summary_response import DisputeSummaryResponse
    from ..models.error_response import ErrorResponse

class Payment_dispute_summaryRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /payment_dispute_summary
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Payment_dispute_summaryRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/payment_dispute_summary{?buyer_username*,limit*,offset*,open_date_from*,open_date_to*,order_id*,payment_dispute_status*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Payment_dispute_summaryRequestBuilderGetQueryParameters]] = None) -> Optional[DisputeSummaryResponse]:
        """
        This method is used to retrieve one or more payment disputes filed against the seller. These payment disputes can be open or recently closed. The following filter types are available in the request payload to control the payment disputes that are returned:<ul><li>Dispute filed against a specific order (<strong>order_id</strong> parameter is used)</li><li>Dispute(s) filed by a specific buyer (<strong>buyer_username</strong> parameter is used)</li><li>Dispute(s) filed within a specific date range (<strong>open_date_from</strong> and/or <strong>open_date_to</strong> parameters are used)</li><li>Disputes in a specific state (<strong>payment_dispute_status</strong> parameter is used)</li></ul>More than one of these filter types can be used together. See the request payload request fields for more information about how each filter is used.<br><br>If none of the filters are used, all open and recently closed payment disputes are returned.<br><br>Pagination is also available. See the <strong>limit</strong> and <strong>offset</strong> fields for more information on how pagination is used for this method.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[DisputeSummaryResponse]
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
        from ..models.dispute_summary_response import DisputeSummaryResponse

        return await self.request_adapter.send_async(request_info, DisputeSummaryResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Payment_dispute_summaryRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method is used to retrieve one or more payment disputes filed against the seller. These payment disputes can be open or recently closed. The following filter types are available in the request payload to control the payment disputes that are returned:<ul><li>Dispute filed against a specific order (<strong>order_id</strong> parameter is used)</li><li>Dispute(s) filed by a specific buyer (<strong>buyer_username</strong> parameter is used)</li><li>Dispute(s) filed within a specific date range (<strong>open_date_from</strong> and/or <strong>open_date_to</strong> parameters are used)</li><li>Disputes in a specific state (<strong>payment_dispute_status</strong> parameter is used)</li></ul>More than one of these filter types can be used together. See the request payload request fields for more information about how each filter is used.<br><br>If none of the filters are used, all open and recently closed payment disputes are returned.<br><br>Pagination is also available. See the <strong>limit</strong> and <strong>offset</strong> fields for more information on how pagination is used for this method.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Payment_dispute_summaryRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Payment_dispute_summaryRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Payment_dispute_summaryRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Payment_dispute_summaryRequestBuilderGetQueryParameters():
        """
        This method is used to retrieve one or more payment disputes filed against the seller. These payment disputes can be open or recently closed. The following filter types are available in the request payload to control the payment disputes that are returned:<ul><li>Dispute filed against a specific order (<strong>order_id</strong> parameter is used)</li><li>Dispute(s) filed by a specific buyer (<strong>buyer_username</strong> parameter is used)</li><li>Dispute(s) filed within a specific date range (<strong>open_date_from</strong> and/or <strong>open_date_to</strong> parameters are used)</li><li>Disputes in a specific state (<strong>payment_dispute_status</strong> parameter is used)</li></ul>More than one of these filter types can be used together. See the request payload request fields for more information about how each filter is used.<br><br>If none of the filters are used, all open and recently closed payment disputes are returned.<br><br>Pagination is also available. See the <strong>limit</strong> and <strong>offset</strong> fields for more information on how pagination is used for this method.
        """
        # This filter is used if the seller wishes to retrieve one or more payment disputes opened by a specific buyer. The string that is passed in to this query parameter is the eBay user ID of the buyer.
        buyer_username: Optional[str] = None

        # The value passed in this query parameter sets the maximum number of payment disputes to return per page of data. The value passed in this field should be an integer from 1 to 200. If this query parameter is not set, up to 200 records will be returned on each page of results.<br><br><strong>Min</strong>: 1<br><br> <strong>Max</strong>: 200<br><br><strong>Default</strong>: 200
        limit: Optional[str] = None

        # This field is used to specify the number of records to skip in the result set before returning the first payment dispute in the paginated response. A zero-based index is used, so if you set the <strong>offset</strong> value to <code>0</code> (default value), the first payment dispute in the result set appears at the top of the response. <br><br>Combine <strong>offset</strong> with the <strong>limit</strong> parameter to control the payment disputes returned in the response. For example, if you supply an <strong>offset</strong> value of <code>0</code> and a <strong>limit</strong> value of <code>10</code>, the response will contain the first 10 payment disputes from the result set that matches the input criteria. If you supply an <strong>offset</strong> value of <code>10</code> and a <strong>limit</strong> value of <code>20</code>, the response will contain payment disputes 11-30 from the result set that matches the input criteria.<br><br><strong>Min</strong>: 0 <br><br><strong>Default</strong>: 0
        offset: Optional[str] = None

        # The <strong>open_date_from</strong> and/or <strong>open_date_to</strong> date filters are used if the seller wishes to retrieve payment disputes opened within a specific date range. A maximum date range that may be set with the <strong>open_date_from</strong> and/or <strong>open_date_to</strong> filters is 90 days. These date filters use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu.<br><br>The <strong>open_date_from</strong> field sets the beginning date of the date range, and can be set as far back as 18 months from the present time. If an <strong>open_date_from</strong> field is used, but an <strong>open_date_to</strong> field is not used, the <strong>open_date_to</strong> value will default to 90 days after the date specified in the <strong>open_date_from</strong> field, or to the present time if less than 90 days in the past.<br><br>The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
        open_date_from: Optional[str] = None

        # The <strong>open_date_from</strong> and/or <strong>open_date_to</strong> date filters are used if the seller wishes to retrieve payment disputes opened within a specific date range. A maximum date range that may be set with the <strong>open_date_from</strong> and/or <strong>open_date_to</strong> filters is 90 days. These date filters use the <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> 24-hour date and time format, and the time zone used is Universal Coordinated Time (UTC), also known as Greenwich Mean Time (GMT), or Zulu.<br><br>The <strong>open_date_to</strong> field sets the ending date of the date range, and can be set up to 90 days from the date set in the <strong>open_date_from</strong> field. <br><br>The ISO 8601 format looks like this: <em>yyyy-MM-ddThh:mm.ss.sssZ</em>. An example would be <code>2019-08-04T19:09:02.768Z</code>.
        open_date_to: Optional[str] = None

        # This filter is used if the seller wishes to retrieve one or more payment disputes filed against a specific order. It is possible that there can be more than one dispute filed against an order if the order has multiple line items. If this filter is used, any other filters are ignored.<br><br>Use the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> method to retrieve order IDs. Order ID values are also shown in My eBay/Seller Hub.
        order_id: Optional[str] = None

        # This filter is used if the seller wishes to only retrieve payment disputes in one or more specific states. To filter by more than one status value, a separate <strong>payment_dispute_status</strong> filter must be used for each value, as shown below:<br><br><i>https://apiz.ebay.com/sell/fulfillment/v1/payment_dispute_summary?payment_dispute_status=OPEN&payment_dispute_status=ACTION_NEEDED</i> <br><br>If no <strong>payment_dispute_status</strong> filter is used, payment disputes in all states are returned in the response.<br><br>See <a href ="/develop/api/sell/fulfillment_api#sell-fulfillment_api-payment_dispute-getpaymentdispute.disputestateenum" target="_blank">DisputeStateEnum</a> type for supported values.
        payment_dispute_status: Optional[str] = None

    
    @dataclass
    class Payment_dispute_summaryRequestBuilderGetRequestConfiguration(RequestConfiguration[Payment_dispute_summaryRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

