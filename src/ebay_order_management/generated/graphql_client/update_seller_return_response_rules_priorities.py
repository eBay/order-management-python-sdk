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

from typing import Annotated, Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel
from .enums import CountryAlpha2Code, CurrencyAlpha3Code, ReturnRuleLogicalOperator


class UpdateSellerReturnResponseRulesPriorities(BaseModel):
    update_seller_return_response_rules_priorities: Union[
        "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesReturnRuleDuplicateRuleIdsError",
        "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesReturnRuleFeatureNotEnabledError",
        "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesReturnRuleInvalidRuleIdsError",
        "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesReturnRuleMissingRuleIdsError",
        "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccess",
    ] = Field(
        alias="updateSellerReturnResponseRulesPriorities", discriminator="typename__"
    )


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesReturnRuleDuplicateRuleIdsError(
    BaseModel
):
    typename__: Literal["ReturnRuleDuplicateRuleIdsError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    duplicate_rule_ids: list[str] = Field(alias="duplicateRuleIds")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesReturnRuleInvalidRuleIdsError(
    BaseModel
):
    typename__: Literal["ReturnRuleInvalidRuleIdsError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    invalid_rule_ids: list[str] = Field(alias="invalidRuleIds")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesReturnRuleMissingRuleIdsError(
    BaseModel
):
    typename__: Literal["ReturnRuleMissingRuleIdsError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    missing_rule_ids: list[str] = Field(alias="missingRuleIds")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccess(
    BaseModel
):
    typename__: Literal["UpdateSellerReturnResponseRulesPrioritiesSuccess"] = Field(
        alias="__typename"
    )
    return_response_rules: list[
        "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRules"
    ] = Field(alias="returnResponseRules")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRules(
    BaseModel
):
    rule_id: str = Field(alias="ruleId")
    name: str
    priority: int
    status: "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesStatus"
    response_strategy: "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesResponseStrategy" = Field(
        alias="responseStrategy"
    )
    condition_set: "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSet" = Field(
        alias="conditionSet"
    )


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesStatus(
    BaseModel
):
    typename__: Literal[
        "ReturnRuleDisabledStatus", "ReturnRuleEnabledStatus", "SellerReturnRuleStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesResponseStrategy(
    BaseModel
):
    typename__: Literal[
        "ReturnResponseKeepItemStrategy",
        "ReturnResponseReturnItemStrategy",
        "ReturnResponseStrategy",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSet(
    BaseModel
):
    operator: ReturnRuleLogicalOperator
    conditions: list[
        Annotated[
            Union[
                "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnItemCategoryCondition",
                "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnItemLocationCountryCondition",
                "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnListingGroupCondition",
                "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnReasonCondition",
                "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnRefundRangeCondition",
                "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnShipmentOriginCountryCondition",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnItemCategoryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemCategoryCondition"] = Field(alias="__typename")
    categories: list[
        "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnItemCategoryConditionCategories"
    ]


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnItemCategoryConditionCategories(
    BaseModel
):
    category_id: str = Field(alias="categoryId")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnItemLocationCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemLocationCountryCondition"] = Field(
        alias="__typename"
    )
    item_location_countries: list[CountryAlpha2Code] = Field(
        alias="itemLocationCountries"
    )


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnListingGroupCondition(
    BaseModel
):
    typename__: Literal["ReturnListingGroupCondition"] = Field(alias="__typename")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnReasonCondition(
    BaseModel
):
    typename__: Literal["ReturnReasonCondition"] = Field(alias="__typename")
    return_reason_list: list[
        "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnReasonConditionReturnReasonList"
    ] = Field(alias="returnReasonList")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnReasonConditionReturnReasonList(
    BaseModel
):
    typename__: Literal[
        "ArrivedLate",
        "Counterfeit",
        "DamagedItemReceived",
        "Defective",
        "DidNotLikeItem",
        "FitCompatibilityIssue",
        "FoundBetterPrice",
        "ItemMiscategorized",
        "ItemNotPickedUp",
        "MissingParts",
        "NoLongerNeedItem",
        "NotAsDescribed",
        "OrderedAccidentally",
        "OrderedWrongSize",
        "OtherReturnReason",
        "PurchaseContractWithdrawal",
        "ReturnReason",
        "ReturnReasonUndisclosed",
        "WrongItemReceived",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnRefundRangeCondition(
    BaseModel
):
    typename__: Literal["ReturnRefundRangeCondition"] = Field(alias="__typename")
    max_refund_amount: Optional[
        "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount"
    ] = Field(alias="maxRefundAmount")
    min_refund_amount: "UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnRefundRangeConditionMinRefundAmount" = Field(
        alias="minRefundAmount"
    )


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnRefundRangeConditionMinRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnShipmentOriginCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnShipmentOriginCountryCondition"] = Field(
        alias="__typename"
    )
    return_shipment_origin_countries: list[CountryAlpha2Code] = Field(
        alias="returnShipmentOriginCountries"
    )


UpdateSellerReturnResponseRulesPriorities.model_rebuild()
UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccess.model_rebuild()
UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRules.model_rebuild()
UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSet.model_rebuild()
UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnItemCategoryCondition.model_rebuild()
UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnReasonCondition.model_rebuild()
UpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesUpdateSellerReturnResponseRulesPrioritiesSuccessReturnResponseRulesConditionSetConditionsReturnRefundRangeCondition.model_rebuild()
