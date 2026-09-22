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
    from ....models.error import Error
    from .check_eligibility.check_eligibility_request_builder import Check_eligibilityRequestBuilder
    from .item.with_cancel_item_request_builder import WithCancelItemRequestBuilder
    from .search.search_request_builder import SearchRequestBuilder

class CancellationRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post-order/v2/cancellation
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new CancellationRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2/cancellation", path_parameters)
    
    def by_cancel_id(self,cancel_id: str) -> WithCancelItemRequestBuilder:
        """
        Gets an item from the ebay_order_management.generated_kiota.post_order_api.postOrder.v2.cancellation.item collection
        param cancel_id: Input the unique identifier for the cancellation request you wish to retrieve. The cancellation ID value is passed in as part of the call URI.
        Returns: WithCancelItemRequestBuilder
        """
        if cancel_id is None:
            raise TypeError("cancel_id cannot be null.")
        from .item.with_cancel_item_request_builder import WithCancelItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["cancelId"] = cancel_id
        return WithCancelItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def post(self,body: bytes, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[bytes]:
        """
        This method initiates an order cancellation on behalf of a seller and, if needed, you can also create an order cancellation on behalf of a buyer.<span class="tablenote"><b>Important!</b> Due to EU &amp; UK Payments regulatory requirements, an additional security verification via Digital Signatures is required for certain API calls that are made on behalf of EU/UK sellers, including this method. Please refer to <a href="/develop/guides/digital-signatures-for-apis" target="_blank">Digital Signatures for APIs</a> to learn more on the impacted APIs and the process to create signature to be included in the HTTP payload. </span>  <p>The buyer use-case for this method provides a way for you to programmatically test your cancellation flows in the Sandbox, as buyers in a production environment normally request order cancellations via the eBay web flows.</p>  <p class="tablenote"><b>Tip:</b> Call <b>POST /post-order/v2/cancellation/check_eligibility</b> before calling this method to ensure the order being considered is eligible to be cancelled.</p>  <p>Orders are eligible for cancellation based on various criteria, such as the cancellation cutoff period for the eBay marketplace on which the order was placed. As an example, the cutoff for <code>EBAY_US</code> is 1 hour after purchase, after which the order becomes ineligible for cancellation. If the order is not eligible for cancellation, you can notify the buyer or seller so they don't proceed with a cancellation request.</p>  <p>When a buyer cancels an order after purchase, it is up to the seller to either reject or approve it the request by calling <b>POST /post-order/v2/cancellation/{cancelId}/reject</b> or <b>POST /post-order/v2/cancellation/{cancelId}/approve</b> methods, respectively.<p>   <p>Sellers can call <b>POST /post-order/v2/cancellation</b> to directly cancel the order.</p> <p>Sellers may cancel an order if they run out of stock on an item and are unable to fulfill the order for up to 30 days after the sale. While the <b>POST /post-order/v2/cancellation/check_eligibility</b> method can be used to check for order cancellation eligibility, the <b>POST /post-order/v2/cancellation</b> method also returns eligibility information in the response. If the order's cancellation eligibility has changed, examine the <b>failureReason</b> field for why the cancellation failed.</p>  <p class="tablenote"><b>Note:</b> Sellers may cancel an order up to 30 days after the sale. However, if a seller has run out of stock on an item and cannot fulfill the order, a cancellation can result in a defect on the seller's account. Also, note there is no negative effect on the seller's account if the seller is cancelling the order at the request of the buyer.</p>   <p class="tablenote"><b>Note:</b> Currently, an entire eligible order can be cancelled, but not individual order line items. For the order to be eligible for cancellation, all of its order line items must be eligible.</p>  
        param body: Binary request body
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
    
    def to_post_request_information(self,body: bytes, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method initiates an order cancellation on behalf of a seller and, if needed, you can also create an order cancellation on behalf of a buyer.<span class="tablenote"><b>Important!</b> Due to EU &amp; UK Payments regulatory requirements, an additional security verification via Digital Signatures is required for certain API calls that are made on behalf of EU/UK sellers, including this method. Please refer to <a href="/develop/guides/digital-signatures-for-apis" target="_blank">Digital Signatures for APIs</a> to learn more on the impacted APIs and the process to create signature to be included in the HTTP payload. </span>  <p>The buyer use-case for this method provides a way for you to programmatically test your cancellation flows in the Sandbox, as buyers in a production environment normally request order cancellations via the eBay web flows.</p>  <p class="tablenote"><b>Tip:</b> Call <b>POST /post-order/v2/cancellation/check_eligibility</b> before calling this method to ensure the order being considered is eligible to be cancelled.</p>  <p>Orders are eligible for cancellation based on various criteria, such as the cancellation cutoff period for the eBay marketplace on which the order was placed. As an example, the cutoff for <code>EBAY_US</code> is 1 hour after purchase, after which the order becomes ineligible for cancellation. If the order is not eligible for cancellation, you can notify the buyer or seller so they don't proceed with a cancellation request.</p>  <p>When a buyer cancels an order after purchase, it is up to the seller to either reject or approve it the request by calling <b>POST /post-order/v2/cancellation/{cancelId}/reject</b> or <b>POST /post-order/v2/cancellation/{cancelId}/approve</b> methods, respectively.<p>   <p>Sellers can call <b>POST /post-order/v2/cancellation</b> to directly cancel the order.</p> <p>Sellers may cancel an order if they run out of stock on an item and are unable to fulfill the order for up to 30 days after the sale. While the <b>POST /post-order/v2/cancellation/check_eligibility</b> method can be used to check for order cancellation eligibility, the <b>POST /post-order/v2/cancellation</b> method also returns eligibility information in the response. If the order's cancellation eligibility has changed, examine the <b>failureReason</b> field for why the cancellation failed.</p>  <p class="tablenote"><b>Note:</b> Sellers may cancel an order up to 30 days after the sale. However, if a seller has run out of stock on an item and cannot fulfill the order, a cancellation can result in a defect on the seller's account. Also, note there is no negative effect on the seller's account if the seller is cancelling the order at the request of the buyer.</p>   <p class="tablenote"><b>Note:</b> Currently, an entire eligible order can be cancelled, but not individual order line items. For the order to be eligible for cancellation, all of its order line items must be eligible.</p>  
        param body: Binary request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/xml, application/json")
        request_info.set_stream_content(body, "application/xml")
        return request_info
    
    def with_url(self,raw_url: str) -> CancellationRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: CancellationRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return CancellationRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def check_eligibility(self) -> Check_eligibilityRequestBuilder:
        """
        The check_eligibility property
        """
        from .check_eligibility.check_eligibility_request_builder import Check_eligibilityRequestBuilder

        return Check_eligibilityRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def search(self) -> SearchRequestBuilder:
        """
        The search property
        """
        from .search.search_request_builder import SearchRequestBuilder

        return SearchRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class CancellationRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

