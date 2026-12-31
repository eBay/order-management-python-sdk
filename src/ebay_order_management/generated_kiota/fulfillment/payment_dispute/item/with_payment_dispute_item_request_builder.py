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
    from ...models.error_response import ErrorResponse
    from ...models.payment_dispute import PaymentDispute
    from .accept.accept_request_builder import AcceptRequestBuilder
    from .activity.activity_request_builder import ActivityRequestBuilder
    from .add_evidence.add_evidence_request_builder import Add_evidenceRequestBuilder
    from .contest.contest_request_builder import ContestRequestBuilder
    from .fetch_evidence_content.fetch_evidence_content_request_builder import Fetch_evidence_contentRequestBuilder
    from .update_evidence.update_evidence_request_builder import Update_evidenceRequestBuilder
    from .upload_evidence_file.upload_evidence_file_request_builder import Upload_evidence_fileRequestBuilder

class WithPayment_dispute_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /payment_dispute/{payment_dispute_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithPayment_dispute_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/payment_dispute/{payment_dispute_id}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[PaymentDispute]:
        """
        This method retrieves detailed information on a specific payment dispute. The payment dispute identifier is passed in as a path parameter at the end of the call URI.<br><br>Below is a summary of the information that is retrieved:<ul><li>Current status of payment dispute</li><li>Amount of the payment dispute</li><li>Reason the payment dispute was opened</li><li>Order and line items associated with the payment dispute</li><li>Seller response options if an action is currently required on the payment dispute</li><li>Details on the results of the payment dispute if it has been closed</li><li>Details on any evidence that was provided by the seller to fight the payment dispute</li></ul>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[PaymentDispute]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ...models.error_response import ErrorResponse

        error_mapping: dict[str, type[ParsableFactory]] = {
            "404": ErrorResponse,
            "500": ErrorResponse,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.payment_dispute import PaymentDispute

        return await self.request_adapter.send_async(request_info, PaymentDispute, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves detailed information on a specific payment dispute. The payment dispute identifier is passed in as a path parameter at the end of the call URI.<br><br>Below is a summary of the information that is retrieved:<ul><li>Current status of payment dispute</li><li>Amount of the payment dispute</li><li>Reason the payment dispute was opened</li><li>Order and line items associated with the payment dispute</li><li>Seller response options if an action is currently required on the payment dispute</li><li>Details on the results of the payment dispute if it has been closed</li><li>Details on any evidence that was provided by the seller to fight the payment dispute</li></ul>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithPayment_dispute_ItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithPayment_dispute_ItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithPayment_dispute_ItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def accept(self) -> AcceptRequestBuilder:
        """
        The accept property
        """
        from .accept.accept_request_builder import AcceptRequestBuilder

        return AcceptRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def activity(self) -> ActivityRequestBuilder:
        """
        The activity property
        """
        from .activity.activity_request_builder import ActivityRequestBuilder

        return ActivityRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def add_evidence(self) -> Add_evidenceRequestBuilder:
        """
        The add_evidence property
        """
        from .add_evidence.add_evidence_request_builder import Add_evidenceRequestBuilder

        return Add_evidenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def contest(self) -> ContestRequestBuilder:
        """
        The contest property
        """
        from .contest.contest_request_builder import ContestRequestBuilder

        return ContestRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def fetch_evidence_content(self) -> Fetch_evidence_contentRequestBuilder:
        """
        The fetch_evidence_content property
        """
        from .fetch_evidence_content.fetch_evidence_content_request_builder import Fetch_evidence_contentRequestBuilder

        return Fetch_evidence_contentRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def update_evidence(self) -> Update_evidenceRequestBuilder:
        """
        The update_evidence property
        """
        from .update_evidence.update_evidence_request_builder import Update_evidenceRequestBuilder

        return Update_evidenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def upload_evidence_file(self) -> Upload_evidence_fileRequestBuilder:
        """
        The upload_evidence_file property
        """
        from .upload_evidence_file.upload_evidence_file_request_builder import Upload_evidence_fileRequestBuilder

        return Upload_evidence_fileRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithPayment_dispute_ItemRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

