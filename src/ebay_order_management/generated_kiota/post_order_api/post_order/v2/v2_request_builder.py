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
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .cancellation.cancellation_request_builder import CancellationRequestBuilder
    from .casemanagement.casemanagement_request_builder import CasemanagementRequestBuilder
    from .inquiry.inquiry_request_builder import InquiryRequestBuilder
    from .return_.return_request_builder import ReturnRequestBuilder

class V2RequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post-order/v2
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new V2RequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2", path_parameters)
    
    @property
    def cancellation(self) -> CancellationRequestBuilder:
        """
        The cancellation property
        """
        from .cancellation.cancellation_request_builder import CancellationRequestBuilder

        return CancellationRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def casemanagement(self) -> CasemanagementRequestBuilder:
        """
        The casemanagement property
        """
        from .casemanagement.casemanagement_request_builder import CasemanagementRequestBuilder

        return CasemanagementRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def inquiry(self) -> InquiryRequestBuilder:
        """
        The inquiry property
        """
        from .inquiry.inquiry_request_builder import InquiryRequestBuilder

        return InquiryRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def return_(self) -> ReturnRequestBuilder:
        """
        The return property
        """
        from .return_.return_request_builder import ReturnRequestBuilder

        return ReturnRequestBuilder(self.request_adapter, self.path_parameters)
    

