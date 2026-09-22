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
    from ......models.error import Error
    from ......models.shipment_info_request import ShipmentInfoRequest
    from .provide_shipment_info_post_response import Provide_shipment_infoPostResponse

class Provide_shipment_infoRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post-order/v2/inquiry/{inquiryId}/provide_shipment_info
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Provide_shipment_infoRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2/inquiry/{inquiryId}/provide_shipment_info", path_parameters)
    
    async def post(self,body: ShipmentInfoRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[Provide_shipment_infoPostResponse]:
        """
        This method can be used to provide shipment tracking and other information about the shipment of an order line item that had an INR inquiry filed against it.<br>
        param body: Base request type for the <b>POST /post-order/v2/inquiry/{inquiryId}/provide_shipment_info</b> method, which is used to provide shipment information about an order line item that is on its way to the buyer.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Provide_shipment_infoPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ......models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .provide_shipment_info_post_response import Provide_shipment_infoPostResponse

        return await self.request_adapter.send_async(request_info, Provide_shipment_infoPostResponse, error_mapping)
    
    def to_post_request_information(self,body: ShipmentInfoRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method can be used to provide shipment tracking and other information about the shipment of an order line item that had an INR inquiry filed against it.<br>
        param body: Base request type for the <b>POST /post-order/v2/inquiry/{inquiryId}/provide_shipment_info</b> method, which is used to provide shipment information about an order line item that is on its way to the buyer.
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
    
    def with_url(self,raw_url: str) -> Provide_shipment_infoRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Provide_shipment_infoRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Provide_shipment_infoRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Provide_shipment_infoRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

