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

from typing import Literal, Union

from pydantic import Field

from .base_model import BaseModel


class DeleteReturnRuleListingGroup(BaseModel):
    delete_return_rule_listing_group: Union[
        "DeleteReturnRuleListingGroupDeleteReturnRuleListingGroupDeleteReturnRuleListingGroupSuccess",
        "DeleteReturnRuleListingGroupDeleteReturnRuleListingGroupReturnRuleFeatureNotEnabledError",
        "DeleteReturnRuleListingGroupDeleteReturnRuleListingGroupReturnRuleListingGroupNotFoundError",
    ] = Field(alias="deleteReturnRuleListingGroup", discriminator="typename__")


class DeleteReturnRuleListingGroupDeleteReturnRuleListingGroupDeleteReturnRuleListingGroupSuccess(
    BaseModel
):
    typename__: Literal["DeleteReturnRuleListingGroupSuccess"] = Field(
        alias="__typename"
    )
    group_name: str = Field(alias="groupName")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class DeleteReturnRuleListingGroupDeleteReturnRuleListingGroupReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class DeleteReturnRuleListingGroupDeleteReturnRuleListingGroupReturnRuleListingGroupNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnRuleListingGroupNotFoundError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


DeleteReturnRuleListingGroup.model_rebuild()
