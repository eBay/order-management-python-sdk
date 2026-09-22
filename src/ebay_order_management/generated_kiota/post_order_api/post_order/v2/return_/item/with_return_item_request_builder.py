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
    from .add_shipping_label.add_shipping_label_request_builder import Add_shipping_labelRequestBuilder
    from .decide.decide_request_builder import DecideRequestBuilder
    from .escalate.escalate_request_builder import EscalateRequestBuilder
    from .file.file_request_builder import FileRequestBuilder
    from .files.files_request_builder import FilesRequestBuilder
    from .issue_refund.issue_refund_request_builder import Issue_refundRequestBuilder
    from .mark_as_received.mark_as_received_request_builder import Mark_as_receivedRequestBuilder
    from .send_message.send_message_request_builder import Send_messageRequestBuilder
    from .tracking.tracking_request_builder import TrackingRequestBuilder

class WithReturnItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post-order/v2/return/{returnId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithReturnItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2/return/{returnId}{?fieldgroups*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[WithReturnItemRequestBuilderGetQueryParameters]] = None) -> Optional[bytes]:
        """
        Use this method to retrieve information on a specific return request. The user can retrieve either the full details or a summary of the return. When applicable, the full response may also include provisional refund state under <b>detail.refundInfo.provisionalRefund</b> to indicate whether a provisional refund was provided before return creation and whether that refund was later reversed.<br>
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
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[WithReturnItemRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Use this method to retrieve information on a specific return request. The user can retrieve either the full details or a summary of the return. When applicable, the full response may also include provisional refund state under <b>detail.refundInfo.provisionalRefund</b> to indicate whether a provisional refund was provided before return creation and whether that refund was later reversed.<br>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/xml, application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithReturnItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithReturnItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithReturnItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def add_shipping_label(self) -> Add_shipping_labelRequestBuilder:
        """
        The add_shipping_label property
        """
        from .add_shipping_label.add_shipping_label_request_builder import Add_shipping_labelRequestBuilder

        return Add_shipping_labelRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def decide(self) -> DecideRequestBuilder:
        """
        The decide property
        """
        from .decide.decide_request_builder import DecideRequestBuilder

        return DecideRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def escalate(self) -> EscalateRequestBuilder:
        """
        The escalate property
        """
        from .escalate.escalate_request_builder import EscalateRequestBuilder

        return EscalateRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def file(self) -> FileRequestBuilder:
        """
        The file property
        """
        from .file.file_request_builder import FileRequestBuilder

        return FileRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def files(self) -> FilesRequestBuilder:
        """
        The files property
        """
        from .files.files_request_builder import FilesRequestBuilder

        return FilesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def issue_refund(self) -> Issue_refundRequestBuilder:
        """
        The issue_refund property
        """
        from .issue_refund.issue_refund_request_builder import Issue_refundRequestBuilder

        return Issue_refundRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def mark_as_received(self) -> Mark_as_receivedRequestBuilder:
        """
        The mark_as_received property
        """
        from .mark_as_received.mark_as_received_request_builder import Mark_as_receivedRequestBuilder

        return Mark_as_receivedRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def send_message(self) -> Send_messageRequestBuilder:
        """
        The send_message property
        """
        from .send_message.send_message_request_builder import Send_messageRequestBuilder

        return Send_messageRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def tracking(self) -> TrackingRequestBuilder:
        """
        The tracking property
        """
        from .tracking.tracking_request_builder import TrackingRequestBuilder

        return TrackingRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithReturnItemRequestBuilderGetQueryParameters():
        """
        Use this method to retrieve information on a specific return request. The user can retrieve either the full details or a summary of the return. When applicable, the full response may also include provisional refund state under <b>detail.refundInfo.provisionalRefund</b> to indicate whether a provisional refund was provided before return creation and whether that refund was later reversed.<br>
        """
        # The <b>fieldgroups</b> query parameter is used to control whether the response has full details on the return request, or just a summarized set of information. One of the values defined in the <a href="types/GetReturnFieldGroupEnum.html">GetReturnFieldGroupEnum</a> type definition must be used here. If this query parameter is not included in the request, its value defaults to <code>FULL</code>, which means that only the <b>detail</b> container will get returned for the return request, and not the <b>summary</b> container.
        fieldgroups: Optional[str] = None

    
    @dataclass
    class WithReturnItemRequestBuilderGetRequestConfiguration(RequestConfiguration[WithReturnItemRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

