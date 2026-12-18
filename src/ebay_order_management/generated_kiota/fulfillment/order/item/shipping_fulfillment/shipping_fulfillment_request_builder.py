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
    from ....models.error_response import ErrorResponse
    from ....models.shipping_fulfillment_details import ShippingFulfillmentDetails
    from ....models.shipping_fulfillment_paged_collection import ShippingFulfillmentPagedCollection
    from .create_additional.create_additional_request_builder import Create_additionalRequestBuilder
    from .item.with_fulfillment_item_request_builder import WithFulfillmentItemRequestBuilder
    from .shipping_fulfillment_post_response import Shipping_fulfillmentPostResponse

class Shipping_fulfillmentRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /order/{order-id}/shipping_fulfillment
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Shipping_fulfillmentRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/order/{order%2Did}/shipping_fulfillment", path_parameters)
    
    def by_fulfillment_id(self,fulfillment_id: str) -> WithFulfillmentItemRequestBuilder:
        """
        Gets an item from the ebay_order_management.generated_kiota.fulfillment.order.item.shipping_fulfillment.item collection
        param fulfillment_id: This path parameter is used to specify the unique identifier of the shipping fulfillment being retrieved.<br><br>Use the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-getshippingfulfillments" target="_blank">getShippingFulfillments</a> method to retrieve fulfillment IDs.
        Returns: WithFulfillmentItemRequestBuilder
        """
        if fulfillment_id is None:
            raise TypeError("fulfillment_id cannot be null.")
        from .item.with_fulfillment_item_request_builder import WithFulfillmentItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["fulfillmentId"] = fulfillment_id
        return WithFulfillmentItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[ShippingFulfillmentPagedCollection]:
        """
        Use this method to retrieve the contents of all fulfillments currently defined for a specified order based on the order's unique identifier, <strong>orderId</strong>. This value is returned in the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> method's <strong>members.orderId</strong> field when you search for orders by creation date or shipment status.<p>An order can have multiple fulfillment IDs, and each fulfillment ID represents a separately created fulfillment/package. This method returns the full list of fulfillments for the order, including those created with <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createshippingfulfillment" target="_blank">createShippingFulfillment</a> and those created with <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a>. Sellers should expect multiple fulfillment records when they use <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a>, and should read every record in the <strong>fulfillments</strong> array to see all packages and tracking numbers for the order.</p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ShippingFulfillmentPagedCollection]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ....models.error_response import ErrorResponse

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorResponse,
            "500": ErrorResponse,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ....models.shipping_fulfillment_paged_collection import ShippingFulfillmentPagedCollection

        return await self.request_adapter.send_async(request_info, ShippingFulfillmentPagedCollection, error_mapping)
    
    async def post(self,body: ShippingFulfillmentDetails, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[Shipping_fulfillmentPostResponse]:
        """
        This method is used by sellers to create the initial shipping fulfillment for the specified order line items.<p>When you group an order's line items into one or more packages, each package requires a corresponding plan for handling, addressing, and shipping; this is shipping fulfillment. Use this method for the first fulfillment created for a shipment/package context: specify the line items (and quantities) included in the package, along with the shipping carrier and tracking number, and eBay associates that package with its tracking information. This method creates one shipping fulfillment for the specified order line items.</p><p>Before using this method, determine which line items are included in the package. If the package has already shipped, you should provide the date of shipment in the request. If no shipment date is provided, the current date and time is used.</p><p><strong>Correcting or replacing fulfillment details:</strong> This method is also appropriate for replace-style corrections and updates. If you call this method again for line items that already have a fulfillment created by a previous <b>createShippingFulfillment</b> call (for example, to submit a corrected tracking number), the new fulfillment supersedes the earlier fulfillment state for those line items instead of being added alongside it. Use this method when you are replacing the originally submitted fulfillment details, not when you are adding another package that must coexist separately.</p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></strong></span></span> Do not use <b>createShippingFulfillment</b> when the seller needs another package to remain separate from the original shipment. Calling this method again with a different tracking number replaces the previous tracking number; it does not add a second one. Use <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a> for additional-package scenarios.</p></div><p><strong>Shipping in multiple packages:</strong> If the same line item must be shipped across multiple packages (including split quantities of a line item or a product shipped as separate physical components), you must use <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a> for each additional package. For different line items in a second package, either method will work, but <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a> is the recommended method for every package after the first, since it keeps the workflow simple and never overwrites an existing fulfillment. See that method for scenario-based call sequence examples.</p><p><strong>Which method should I use?</strong></p><table border="1" cellpadding="4"><tr><th>Seller scenario</th><th>Recommended method</th></tr><tr><td>First shipment/package for an order</td><td>createShippingFulfillment</td></tr><tr><td>Seller wants to correct or replace the original fulfillment details</td><td>createShippingFulfillment</td></tr><tr><td>Seller needs another package/tracking number while preserving the original fulfillment</td><td>createAdditionalShippingFulfillment</td></tr><tr><td>Seller ships the same line item across multiple packages</td><td>createAdditionalShippingFulfillment</td></tr><tr><td>Seller splits quantities of one or more line items across packages</td><td>createAdditionalShippingFulfillment</td></tr><tr><td>Seller regroups quantities from different line items into a new package</td><td>createAdditionalShippingFulfillment</td></tr></table><p><strong>Retrieving the resulting fulfillments:</strong> An order can have multiple fulfillment IDs. Each fulfillment ID represents a separately created fulfillment/package. Use <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-getshippingfulfillments" target="_blank">getShippingFulfillments</a> to retrieve the full list of fulfillments for the order, or <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-getshippingfulfillment" target="_blank">getShippingFulfillment</a> to retrieve one fulfillment by its <code>fulfillmentId</code>. Sellers should expect multiple fulfillment records for an order whenever they use <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a>.</p><p>This method can also be used to provide proof of delivery for contested payment disputes. To do so, create a shipping fulfillment and provide shipment tracking information for all line items involved in the dispute. eBay will then pick up this information for the dispute directly.</p>
        param body: fulfillment payload
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Shipping_fulfillmentPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ....models.error_response import ErrorResponse

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorResponse,
            "409": ErrorResponse,
            "500": ErrorResponse,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .shipping_fulfillment_post_response import Shipping_fulfillmentPostResponse

        return await self.request_adapter.send_async(request_info, Shipping_fulfillmentPostResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Use this method to retrieve the contents of all fulfillments currently defined for a specified order based on the order's unique identifier, <strong>orderId</strong>. This value is returned in the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-order-getorders" target="_blank">getOrders</a> method's <strong>members.orderId</strong> field when you search for orders by creation date or shipment status.<p>An order can have multiple fulfillment IDs, and each fulfillment ID represents a separately created fulfillment/package. This method returns the full list of fulfillments for the order, including those created with <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createshippingfulfillment" target="_blank">createShippingFulfillment</a> and those created with <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a>. Sellers should expect multiple fulfillment records when they use <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a>, and should read every record in the <strong>fulfillments</strong> array to see all packages and tracking numbers for the order.</p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: ShippingFulfillmentDetails, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method is used by sellers to create the initial shipping fulfillment for the specified order line items.<p>When you group an order's line items into one or more packages, each package requires a corresponding plan for handling, addressing, and shipping; this is shipping fulfillment. Use this method for the first fulfillment created for a shipment/package context: specify the line items (and quantities) included in the package, along with the shipping carrier and tracking number, and eBay associates that package with its tracking information. This method creates one shipping fulfillment for the specified order line items.</p><p>Before using this method, determine which line items are included in the package. If the package has already shipped, you should provide the date of shipment in the request. If no shipment date is provided, the current date and time is used.</p><p><strong>Correcting or replacing fulfillment details:</strong> This method is also appropriate for replace-style corrections and updates. If you call this method again for line items that already have a fulfillment created by a previous <b>createShippingFulfillment</b> call (for example, to submit a corrected tracking number), the new fulfillment supersedes the earlier fulfillment state for those line items instead of being added alongside it. Use this method when you are replacing the originally submitted fulfillment details, not when you are adding another package that must coexist separately.</p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></strong></span></span> Do not use <b>createShippingFulfillment</b> when the seller needs another package to remain separate from the original shipment. Calling this method again with a different tracking number replaces the previous tracking number; it does not add a second one. Use <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a> for additional-package scenarios.</p></div><p><strong>Shipping in multiple packages:</strong> If the same line item must be shipped across multiple packages (including split quantities of a line item or a product shipped as separate physical components), you must use <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a> for each additional package. For different line items in a second package, either method will work, but <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a> is the recommended method for every package after the first, since it keeps the workflow simple and never overwrites an existing fulfillment. See that method for scenario-based call sequence examples.</p><p><strong>Which method should I use?</strong></p><table border="1" cellpadding="4"><tr><th>Seller scenario</th><th>Recommended method</th></tr><tr><td>First shipment/package for an order</td><td>createShippingFulfillment</td></tr><tr><td>Seller wants to correct or replace the original fulfillment details</td><td>createShippingFulfillment</td></tr><tr><td>Seller needs another package/tracking number while preserving the original fulfillment</td><td>createAdditionalShippingFulfillment</td></tr><tr><td>Seller ships the same line item across multiple packages</td><td>createAdditionalShippingFulfillment</td></tr><tr><td>Seller splits quantities of one or more line items across packages</td><td>createAdditionalShippingFulfillment</td></tr><tr><td>Seller regroups quantities from different line items into a new package</td><td>createAdditionalShippingFulfillment</td></tr></table><p><strong>Retrieving the resulting fulfillments:</strong> An order can have multiple fulfillment IDs. Each fulfillment ID represents a separately created fulfillment/package. Use <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-getshippingfulfillments" target="_blank">getShippingFulfillments</a> to retrieve the full list of fulfillments for the order, or <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-getshippingfulfillment" target="_blank">getShippingFulfillment</a> to retrieve one fulfillment by its <code>fulfillmentId</code>. Sellers should expect multiple fulfillment records for an order whenever they use <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-shipping_fulfillment-createadditionalshippingfulfillment" target="_blank">createAdditionalShippingFulfillment</a>.</p><p>This method can also be used to provide proof of delivery for contested payment disputes. To do so, create a shipping fulfillment and provide shipment tracking information for all line items involved in the dispute. eBay will then pick up this information for the dispute directly.</p>
        param body: fulfillment payload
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
    
    def with_url(self,raw_url: str) -> Shipping_fulfillmentRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Shipping_fulfillmentRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Shipping_fulfillmentRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def create_additional(self) -> Create_additionalRequestBuilder:
        """
        The create_additional property
        """
        from .create_additional.create_additional_request_builder import Create_additionalRequestBuilder

        return Create_additionalRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class Shipping_fulfillmentRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class Shipping_fulfillmentRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

