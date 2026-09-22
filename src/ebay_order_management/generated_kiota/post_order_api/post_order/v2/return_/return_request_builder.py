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
    from ....models.create_return_request import CreateReturnRequest
    from ....models.error import Error
    from .item.with_return_item_request_builder import WithReturnItemRequestBuilder
    from .preference.preference_request_builder import PreferenceRequestBuilder
    from .search.search_request_builder import SearchRequestBuilder

class ReturnRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post-order/v2/return
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ReturnRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2/return{?fieldgroups*}", path_parameters)
    
    def by_return_id(self,return_id: str) -> WithReturnItemRequestBuilder:
        """
        Gets an item from the ebay_order_management.generated_kiota.post_order_api.postOrder.v2.return.item collection
        param return_id: The unique eBay-assigned ID of the return request. This field is required to identify the return request that the user wishes to retrieve. The return ID value is passed in as part of the call URI.
        Returns: WithReturnItemRequestBuilder
        """
        if return_id is None:
            raise TypeError("return_id cannot be null.")
        from .item.with_return_item_request_builder import WithReturnItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["returnId"] = return_id
        return WithReturnItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def post(self,body: CreateReturnRequest, request_configuration: Optional[RequestConfiguration[ReturnRequestBuilderPostQueryParameters]] = None) -> Optional[bytes]:
        """
        This method is used to create a return request on behalf of the buyer. If you are converting a return request draft into an actual return request, you must include the <b>draftId</b> field in the request. Whether you are creating a return request directly, or converting a return request draft into a return request, you must include values for the <b>itemId</b>, <b>transactionId</b>, <b>reason</b>, <b>returnQuantity</b>, and <b>type</b> fields.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>If the <b>fieldgroups</b> query parameter is set to <code>FULL</code>, the response may also include provisional refund information under <b>detail.detail.refundInfo.provisionalRefund</b>, since the full response uses the same return detail type returned by the <b>Get Return</b> call.</span></p><br>
        param body: The base request type of the <b>POST /post-order/v2/return</b> method, which allows you to create a return request from scratch or to convert a return request draft into a return request.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: bytes
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ....models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        return await self.request_adapter.send_primitive_async(request_info, "bytes", error_mapping)
    
    def to_post_request_information(self,body: CreateReturnRequest, request_configuration: Optional[RequestConfiguration[ReturnRequestBuilderPostQueryParameters]] = None) -> RequestInformation:
        """
        This method is used to create a return request on behalf of the buyer. If you are converting a return request draft into an actual return request, you must include the <b>draftId</b> field in the request. Whether you are creating a return request directly, or converting a return request draft into a return request, you must include values for the <b>itemId</b>, <b>transactionId</b>, <b>reason</b>, <b>returnQuantity</b>, and <b>type</b> fields.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>If the <b>fieldgroups</b> query parameter is set to <code>FULL</code>, the response may also include provisional refund information under <b>detail.detail.refundInfo.provisionalRefund</b>, since the full response uses the same return detail type returned by the <b>Get Return</b> call.</span></p><br>
        param body: The base request type of the <b>POST /post-order/v2/return</b> method, which allows you to create a return request from scratch or to convert a return request draft into a return request.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/xml, application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> ReturnRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ReturnRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ReturnRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def preference(self) -> PreferenceRequestBuilder:
        """
        The preference property
        """
        from .preference.preference_request_builder import PreferenceRequestBuilder

        return PreferenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def search(self) -> SearchRequestBuilder:
        """
        The search property
        """
        from .search.search_request_builder import SearchRequestBuilder

        return SearchRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class ReturnRequestBuilderPostQueryParameters():
        """
        This method is used to create a return request on behalf of the buyer. If you are converting a return request draft into an actual return request, you must include the <b>draftId</b> field in the request. Whether you are creating a return request directly, or converting a return request draft into a return request, you must include values for the <b>itemId</b>, <b>transactionId</b>, <b>reason</b>, <b>returnQuantity</b>, and <b>type</b> fields.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>If the <b>fieldgroups</b> query parameter is set to <code>FULL</code>, the response may also include provisional refund information under <b>detail.detail.refundInfo.provisionalRefund</b>, since the full response uses the same return detail type returned by the <b>Get Return</b> call.</span></p><br>
        """
        # The <b>fieldgroups</b> query parameter is used to control the detail level that is returned in the response. One of the values defined in the <a href="types/GetReturnFieldGroupEnum.html">GetReturnFieldGroupEnum</a> type definition must be used here. If this query parameter is not included in the request, its value defaults to <code>NONE</code>, which means that only the <b>returnId</b> value for the newly-created return request will be in the response.
        fieldgroups: Optional[str] = None

    
    @dataclass
    class ReturnRequestBuilderPostRequestConfiguration(RequestConfiguration[ReturnRequestBuilderPostQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

