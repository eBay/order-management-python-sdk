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
    from .....models.case_details_response import CaseDetailsResponse
    from .....models.error import Error
    from .appeal.appeal_request_builder import AppealRequestBuilder
    from .close.close_request_builder import CloseRequestBuilder
    from .issue_refund.issue_refund_request_builder import Issue_refundRequestBuilder
    from .provide_return_address.provide_return_address_request_builder import Provide_return_addressRequestBuilder
    from .provide_shipment_info.provide_shipment_info_request_builder import Provide_shipment_infoRequestBuilder

class WithCaseItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post-order/v2/casemanagement/{caseId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithCaseItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2/casemanagement/{caseId}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CaseDetailsResponse]:
        """
        This method can be used on behalf of buyers and sellers to retrieve detailed information on a case, including case history and (if applicable) refund information, appeal information, and shipment tracking information. <br/><br/>The case is identified by the <code>caseId</code> value that is passed in as part of the call URI. You must be involved in the case in order to retrieve the case details.<br>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CaseDetailsResponse]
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
        from .....models.case_details_response import CaseDetailsResponse

        return await self.request_adapter.send_async(request_info, CaseDetailsResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method can be used on behalf of buyers and sellers to retrieve detailed information on a case, including case history and (if applicable) refund information, appeal information, and shipment tracking information. <br/><br/>The case is identified by the <code>caseId</code> value that is passed in as part of the call URI. You must be involved in the case in order to retrieve the case details.<br>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithCaseItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithCaseItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithCaseItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def appeal(self) -> AppealRequestBuilder:
        """
        The appeal property
        """
        from .appeal.appeal_request_builder import AppealRequestBuilder

        return AppealRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def close(self) -> CloseRequestBuilder:
        """
        The close property
        """
        from .close.close_request_builder import CloseRequestBuilder

        return CloseRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def issue_refund(self) -> Issue_refundRequestBuilder:
        """
        The issue_refund property
        """
        from .issue_refund.issue_refund_request_builder import Issue_refundRequestBuilder

        return Issue_refundRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def provide_return_address(self) -> Provide_return_addressRequestBuilder:
        """
        The provide_return_address property
        """
        from .provide_return_address.provide_return_address_request_builder import Provide_return_addressRequestBuilder

        return Provide_return_addressRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def provide_shipment_info(self) -> Provide_shipment_infoRequestBuilder:
        """
        The provide_shipment_info property
        """
        from .provide_shipment_info.provide_shipment_info_request_builder import Provide_shipment_infoRequestBuilder

        return Provide_shipment_infoRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithCaseItemRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

