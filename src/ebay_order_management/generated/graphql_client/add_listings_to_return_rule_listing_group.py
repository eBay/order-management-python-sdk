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


class AddListingsToReturnRuleListingGroup(BaseModel):
    add_listings_to_return_rule_listing_group: Union[
        "AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleFeatureNotEnabledError",
        "AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroup",
        "AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroupDuplicateListingError",
        "AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroupMaxSizeExceededError",
        "AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroupNotFoundError",
        "AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingIdsPerRequestLimitExceededError",
    ] = Field(alias="addListingsToReturnRuleListingGroup", discriminator="typename__")


class AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroup(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroup"] = Field(alias="__typename")
    listings: list[
        "AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroupListings"
    ]
    group_name: str = Field(alias="groupName")
    pagination: "AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroupPagination"
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroupListings(
    BaseModel
):
    listing_id: str = Field(alias="listingId")


class AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroupPagination(
    BaseModel
):
    previous_cursor: Optional[str] = Field(alias="previousCursor")
    next_cursor: Optional[str] = Field(alias="nextCursor")


class AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroupDuplicateListingError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroupDuplicateListingError"] = Field(
        alias="__typename"
    )
    duplicate_listing_ids: list[str] = Field(alias="duplicateListingIds")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroupMaxSizeExceededError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroupMaxSizeExceededError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    group_listing_limit: int = Field(alias="groupListingLimit")


class AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroupNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroupNotFoundError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingIdsPerRequestLimitExceededError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingIdsPerRequestLimitExceededError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    per_request_limit: int = Field(alias="perRequestLimit")
    requested_count: int = Field(alias="requestedCount")


AddListingsToReturnRuleListingGroup.model_rebuild()
AddListingsToReturnRuleListingGroupAddListingsToReturnRuleListingGroupReturnRuleListingGroup.model_rebuild()
