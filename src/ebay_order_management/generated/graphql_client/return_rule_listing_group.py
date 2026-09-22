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

from typing import Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel


class ReturnRuleListingGroup(BaseModel):
    return_rule_listing_group: Union[
        "ReturnRuleListingGroupReturnRuleListingGroupReturnRuleListingGroup",
        "ReturnRuleListingGroupReturnRuleListingGroupReturnRuleListingGroupNotFoundError",
    ] = Field(alias="returnRuleListingGroup", discriminator="typename__")


class ReturnRuleListingGroupReturnRuleListingGroupReturnRuleListingGroup(BaseModel):
    typename__: Literal["ReturnRuleListingGroup"] = Field(alias="__typename")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")
    group_name: str = Field(alias="groupName")
    listings: list[
        "ReturnRuleListingGroupReturnRuleListingGroupReturnRuleListingGroupListings"
    ]
    pagination: (
        "ReturnRuleListingGroupReturnRuleListingGroupReturnRuleListingGroupPagination"
    )


class ReturnRuleListingGroupReturnRuleListingGroupReturnRuleListingGroupListings(
    BaseModel
):
    listing_id: str = Field(alias="listingId")


class ReturnRuleListingGroupReturnRuleListingGroupReturnRuleListingGroupPagination(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


class ReturnRuleListingGroupReturnRuleListingGroupReturnRuleListingGroupNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroupNotFoundError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


ReturnRuleListingGroup.model_rebuild()
ReturnRuleListingGroupReturnRuleListingGroupReturnRuleListingGroup.model_rebuild()
