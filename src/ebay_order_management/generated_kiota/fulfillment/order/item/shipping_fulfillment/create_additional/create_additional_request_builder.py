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
    from .....models.error_response import ErrorResponse
    from .....models.shipping_tracking_details import ShippingTrackingDetails

class Create_additionalRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /order/{order-id}/shipping_fulfillment/create_additional
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Create_additionalRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/order/{order%2Did}/shipping_fulfillment/create_additional", path_parameters)
    
    async def post(self,body: ShippingTrackingDetails, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> None:
        """
        This method is used by sellers to add an additional shipping fulfillment for an order shipped in multiple packages. Each call creates one additional shipping fulfillment for the specified order line items and associates that package with its own tracking number and shipping carrier. Use this method when an order is fulfilled across multiple packages and each package needs to be tracked separately, including when the same line item is shipped in more than one package.<p>Before using this method, determine which line items are included in the additional package. If the package has already shipped, provide the shipment date in the request. If no shipment date is provided, the current date and time are used.</p><p>After using <b>createAdditionalShippingFulfillment</b>, do not use <b>createShippingFulfillment</b> unless you intend to replace all previously entered fulfillment information.</p>
        param body: Details of the additional shipping fulfillment to create for the order.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: None
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from .....models.error_response import ErrorResponse

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorResponse,
            "403": ErrorResponse,
            "500": ErrorResponse,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        return await self.request_adapter.send_no_response_content_async(request_info, error_mapping)
    
    def to_post_request_information(self,body: ShippingTrackingDetails, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method is used by sellers to add an additional shipping fulfillment for an order shipped in multiple packages. Each call creates one additional shipping fulfillment for the specified order line items and associates that package with its own tracking number and shipping carrier. Use this method when an order is fulfilled across multiple packages and each package needs to be tracked separately, including when the same line item is shipped in more than one package.<p>Before using this method, determine which line items are included in the additional package. If the package has already shipped, provide the shipment date in the request. If no shipment date is provided, the current date and time are used.</p><p>After using <b>createAdditionalShippingFulfillment</b>, do not use <b>createShippingFulfillment</b> unless you intend to replace all previously entered fulfillment information.</p>
        param body: Details of the additional shipping fulfillment to create for the order.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> Create_additionalRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Create_additionalRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Create_additionalRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Create_additionalRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

