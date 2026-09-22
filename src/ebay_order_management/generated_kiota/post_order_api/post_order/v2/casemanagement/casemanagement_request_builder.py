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
    from .item.with_case_item_request_builder import WithCaseItemRequestBuilder
    from .search.search_request_builder import SearchRequestBuilder

class CasemanagementRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post-order/v2/casemanagement
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new CasemanagementRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post-order/v2/casemanagement", path_parameters)
    
    def by_case_id(self,case_id: str) -> WithCaseItemRequestBuilder:
        """
        Gets an item from the ebay_order_management.generated_kiota.post_order_api.postOrder.v2.casemanagement.item collection
        param case_id: The unique identifier of a case. This URI parameter is required in order to identify the case to retrieve. The case ID value is passed in as part of the call URI. The buyer or seller must be involved in the case in order to retrieve details on the specified case.
        Returns: WithCaseItemRequestBuilder
        """
        if case_id is None:
            raise TypeError("case_id cannot be null.")
        from .item.with_case_item_request_builder import WithCaseItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["caseId"] = case_id
        return WithCaseItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    @property
    def search(self) -> SearchRequestBuilder:
        """
        The search property
        """
        from .search.search_request_builder import SearchRequestBuilder

        return SearchRequestBuilder(self.request_adapter, self.path_parameters)
    

