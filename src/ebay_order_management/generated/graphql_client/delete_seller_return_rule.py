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


class DeleteSellerReturnRule(BaseModel):
    delete_seller_return_rule: Union[
        "DeleteSellerReturnRuleDeleteSellerReturnRuleDeleteSellerReturnRuleSuccess",
        "DeleteSellerReturnRuleDeleteSellerReturnRuleReturnRuleFeatureNotEnabledError",
        "DeleteSellerReturnRuleDeleteSellerReturnRuleReturnRuleNotFoundError",
    ] = Field(alias="deleteSellerReturnRule", discriminator="typename__")


class DeleteSellerReturnRuleDeleteSellerReturnRuleDeleteSellerReturnRuleSuccess(
    BaseModel
):
    typename__: Literal["DeleteSellerReturnRuleSuccess"] = Field(alias="__typename")
    rule_id: str = Field(alias="ruleId")
    name: str


class DeleteSellerReturnRuleDeleteSellerReturnRuleReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class DeleteSellerReturnRuleDeleteSellerReturnRuleReturnRuleNotFoundError(BaseModel):
    typename__: Literal["ReturnRuleNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_rule_id: str = Field(alias="requestedRuleId")


DeleteSellerReturnRule.model_rebuild()
