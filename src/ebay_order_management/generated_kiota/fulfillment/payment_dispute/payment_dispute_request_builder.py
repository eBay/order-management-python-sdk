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
    from .item.with_payment_dispute_item_request_builder import WithPayment_dispute_ItemRequestBuilder

class Payment_disputeRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /payment_dispute
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Payment_disputeRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/payment_dispute", path_parameters)
    
    def by_payment_dispute_id(self,payment_dispute_id: str) -> WithPayment_dispute_ItemRequestBuilder:
        """
        Gets an item from the ebay_order_management.generated_kiota.fulfillment.payment_dispute.item collection
        param payment_dispute_id: This parameter is used to specify the unique identifier of the payment dispute being retrieved.<br><br> Use the <a href="/develop/api/sell/fulfillment_api#sell-fulfillment_api-payment_dispute-getpaymentdisputesummaries" target="_blank ">getPaymentDisputeSummaries</a> method to retrieve payment dispute IDs.
        Returns: WithPayment_dispute_ItemRequestBuilder
        """
        if payment_dispute_id is None:
            raise TypeError("payment_dispute_id cannot be null.")
        from .item.with_payment_dispute_item_request_builder import WithPayment_dispute_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["payment_dispute_id"] = payment_dispute_id
        return WithPayment_dispute_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    

