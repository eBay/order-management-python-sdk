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
    from .approve.approve_request_builder import ApproveRequestBuilder
    from .confirm.confirm_request_builder import ConfirmRequestBuilder
    from .reject.reject_request_builder import RejectRequestBuilder

class WithCancelItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post-order/v2/cancellation/{cancelId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithCancelItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2/cancellation/{cancelId}{?fieldgroups*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[WithCancelItemRequestBuilderGetQueryParameters]] = None) -> Optional[bytes]:
        """
        This method retrieves the details of a specific cancellation request.  <br/><br/>The response from this method depends on the value set for the <b>fieldgroups</b> query parameter. If the value of <b>fieldgroups</b> is set to <code>SUMMARY</code>, the response payload is identical to the payload retrieved in the <b>GET /post-order/v2/cancellation/search</b> method. If you set the value of <b>fieldgroups</b> to <code>FULL</code>, the response includes a history of each cancellation request and the list of each line item in the order.<br>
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
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[WithCancelItemRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves the details of a specific cancellation request.  <br/><br/>The response from this method depends on the value set for the <b>fieldgroups</b> query parameter. If the value of <b>fieldgroups</b> is set to <code>SUMMARY</code>, the response payload is identical to the payload retrieved in the <b>GET /post-order/v2/cancellation/search</b> method. If you set the value of <b>fieldgroups</b> to <code>FULL</code>, the response includes a history of each cancellation request and the list of each line item in the order.<br>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/xml, application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithCancelItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithCancelItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithCancelItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def approve(self) -> ApproveRequestBuilder:
        """
        The approve property
        """
        from .approve.approve_request_builder import ApproveRequestBuilder

        return ApproveRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def confirm(self) -> ConfirmRequestBuilder:
        """
        The confirm property
        """
        from .confirm.confirm_request_builder import ConfirmRequestBuilder

        return ConfirmRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def reject(self) -> RejectRequestBuilder:
        """
        The reject property
        """
        from .reject.reject_request_builder import RejectRequestBuilder

        return RejectRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithCancelItemRequestBuilderGetQueryParameters():
        """
        This method retrieves the details of a specific cancellation request.  <br/><br/>The response from this method depends on the value set for the <b>fieldgroups</b> query parameter. If the value of <b>fieldgroups</b> is set to <code>SUMMARY</code>, the response payload is identical to the payload retrieved in the <b>GET /post-order/v2/cancellation/search</b> method. If you set the value of <b>fieldgroups</b> to <code>FULL</code>, the response includes a history of each cancellation request and the list of each line item in the order.<br>
        """
        # The value set in this query parameter controls the level of detail that is returned in the response. One of the values defined in the <a href="/devzone/post-order/types/GetCancelFieldGroup.html">GetCancelFieldGroup</a> type definition must be used in this query parameter. <br/><br/> <b>Default:</b> <code>FULL</code>. For implementation help, refer to eBay API documentation at https://developer.ebay.com/api-docs/post-order/post-order/types/can:GetCancelFieldGroup
        fieldgroups: Optional[str] = None

    
    @dataclass
    class WithCancelItemRequestBuilderGetRequestConfiguration(RequestConfiguration[WithCancelItemRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

