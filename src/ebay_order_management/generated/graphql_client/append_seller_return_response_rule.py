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


class AppendSellerReturnResponseRule(BaseModel):
    append_seller_return_response_rule: Union[
        "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRule",
        "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleFeatureNotEnabledError",
        "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleInvalidConditionsError",
        "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleLimitExceededError",
        "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleMissingConditionError",
        "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleNameError",
    ] = Field(alias="appendSellerReturnResponseRule", discriminator="typename__")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRule(
    BaseModel
):
    typename__: Literal["ReturnResponseRule"] = Field(alias="__typename")
    rule_id: str = Field(alias="ruleId")
    name: str
    priority: int
    status: "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleStatus"
    response_strategy: "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleResponseStrategy" = Field(
        alias="responseStrategy"
    )
    condition_set: "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSet" = Field(
        alias="conditionSet"
    )


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleStatus(
    BaseModel
):
    typename__: Literal[
        "ReturnRuleDisabledStatus", "ReturnRuleEnabledStatus", "SellerReturnRuleStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleResponseStrategy(
    BaseModel
):
    typename__: Literal[
        "ReturnResponseKeepItemStrategy",
        "ReturnResponseReturnItemStrategy",
        "ReturnResponseStrategy",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSet(
    BaseModel
):
    operator: ReturnRuleLogicalOperator
    conditions: list[
        Annotated[
            Union[
                "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnItemCategoryCondition",
                "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnItemLocationCountryCondition",
                "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnListingGroupCondition",
                "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnReasonCondition",
                "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnRefundRangeCondition",
                "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnShipmentOriginCountryCondition",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnItemCategoryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemCategoryCondition"] = Field(alias="__typename")
    categories: list[
        "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnItemCategoryConditionCategories"
    ]


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnItemCategoryConditionCategories(
    BaseModel
):
    category_id: str = Field(alias="categoryId")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnItemLocationCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemLocationCountryCondition"] = Field(
        alias="__typename"
    )
    item_location_countries: list[CountryAlpha2Code] = Field(
        alias="itemLocationCountries"
    )


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnListingGroupCondition(
    BaseModel
):
    typename__: Literal["ReturnListingGroupCondition"] = Field(alias="__typename")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnReasonCondition(
    BaseModel
):
    typename__: Literal["ReturnReasonCondition"] = Field(alias="__typename")
    return_reason_list: list[
        "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnReasonConditionReturnReasonList"
    ] = Field(alias="returnReasonList")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnReasonConditionReturnReasonList(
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


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnRefundRangeCondition(
    BaseModel
):
    typename__: Literal["ReturnRefundRangeCondition"] = Field(alias="__typename")
    min_refund_amount: "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount" = Field(
        alias="minRefundAmount"
    )
    max_refund_amount: Optional[
        "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount"
    ] = Field(alias="maxRefundAmount")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnShipmentOriginCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnShipmentOriginCountryCondition"] = Field(
        alias="__typename"
    )
    return_shipment_origin_countries: list[CountryAlpha2Code] = Field(
        alias="returnShipmentOriginCountries"
    )


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_message: str = Field(alias="errorMessage")
    error_code: str = Field(alias="errorCode")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleInvalidConditionsError(
    BaseModel
):
    typename__: Literal["ReturnRuleInvalidConditionsError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    rule_condition_violation: list[
        "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleInvalidConditionsErrorRuleConditionViolation"
    ] = Field(alias="ruleConditionViolation")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleInvalidConditionsErrorRuleConditionViolation(
    BaseModel
):
    typename__: Literal[
        "ReturnRuleConditionViolation",
        "ReturnRuleDuplicateConditionViolation",
        "ReturnRuleItemCategoryConditionViolation",
        "ReturnRuleItemLocationCountryViolation",
        "ReturnRuleListingGroupConditionViolation",
        "ReturnRuleRefundRangeConditionViolation",
        "ReturnRuleShipmentOriginCountryViolation",
    ] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleLimitExceededError(
    BaseModel
):
    typename__: Literal["ReturnRuleLimitExceededError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    max_allowed: int = Field(alias="maxAllowed")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleMissingConditionError(
    BaseModel
):
    typename__: Literal["ReturnRuleMissingConditionError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleNameError(
    BaseModel
):
    typename__: Literal["ReturnRuleNameError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    contains_invalid_characters: bool = Field(alias="containsInvalidCharacters")
    duplicate_rule_name: bool = Field(alias="duplicateRuleName")
    name_constraint: "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleNameErrorNameConstraint" = Field(
        alias="nameConstraint"
    )


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleNameErrorNameConstraint(
    BaseModel
):
    character_limit: "AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleNameErrorNameConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )
    allowed_pattern: str = Field(alias="allowedPattern")


class AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleNameErrorNameConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


AppendSellerReturnResponseRule.model_rebuild()
AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRule.model_rebuild()
AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSet.model_rebuild()
AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnItemCategoryCondition.model_rebuild()
AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnReasonCondition.model_rebuild()
AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnResponseRuleConditionSetConditionsReturnRefundRangeCondition.model_rebuild()
AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleInvalidConditionsError.model_rebuild()
AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleNameError.model_rebuild()
AppendSellerReturnResponseRuleAppendSellerReturnResponseRuleReturnRuleNameErrorNameConstraint.model_rebuild()
