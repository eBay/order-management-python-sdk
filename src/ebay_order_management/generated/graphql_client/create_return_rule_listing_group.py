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


class CreateReturnRuleListingGroup(BaseModel):
    create_return_rule_listing_group: Union[
        "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleFeatureNotEnabledError",
        "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroup",
        "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupDuplicateListingError",
        "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupInvalidNameError",
        "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupMaxSizeExceededError",
        "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupQuotaExceededError",
        "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingIdsPerRequestLimitExceededError",
    ] = Field(alias="createReturnRuleListingGroup", discriminator="typename__")


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_message: str = Field(alias="errorMessage")
    error_code: str = Field(alias="errorCode")


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroup(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroup"] = Field(alias="__typename")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")
    group_name: str = Field(alias="groupName")
    listings: list[
        "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupListings"
    ]
    pagination: "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupPagination"


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupListings(
    BaseModel
):
    listing_id: str = Field(alias="listingId")


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupPagination(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupDuplicateListingError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroupDuplicateListingError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    duplicate_listing_ids: list[str] = Field(alias="duplicateListingIds")


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupInvalidNameError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroupInvalidNameError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    contains_invalid_characters: bool = Field(alias="containsInvalidCharacters")
    duplicate_group_name: bool = Field(alias="duplicateGroupName")
    name_constraint: "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupInvalidNameErrorNameConstraint" = Field(
        alias="nameConstraint"
    )


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupInvalidNameErrorNameConstraint(
    BaseModel
):
    character_limit: "CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupInvalidNameErrorNameConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )
    allowed_pattern: str = Field(alias="allowedPattern")


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupInvalidNameErrorNameConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupMaxSizeExceededError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroupMaxSizeExceededError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    group_listing_limit: int = Field(alias="groupListingLimit")
    error_message: str = Field(alias="errorMessage")


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupQuotaExceededError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroupQuotaExceededError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    max_allowed_lists: int = Field(alias="maxAllowedLists")


class CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingIdsPerRequestLimitExceededError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingIdsPerRequestLimitExceededError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    per_request_limit: int = Field(alias="perRequestLimit")
    requested_count: int = Field(alias="requestedCount")


CreateReturnRuleListingGroup.model_rebuild()
CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroup.model_rebuild()
CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupInvalidNameError.model_rebuild()
CreateReturnRuleListingGroupCreateReturnRuleListingGroupReturnRuleListingGroupInvalidNameErrorNameConstraint.model_rebuild()
