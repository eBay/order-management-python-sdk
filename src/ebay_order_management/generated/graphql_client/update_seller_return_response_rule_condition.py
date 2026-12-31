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


class UpdateSellerReturnResponseRuleCondition(BaseModel):
    update_seller_return_response_rule_condition: Union[
        "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRule",
        "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleFeatureNotEnabledError",
        "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleInvalidConditionsError",
        "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleMissingConditionError",
        "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleNameError",
        "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleNotFoundError",
    ] = Field(
        alias="updateSellerReturnResponseRuleCondition", discriminator="typename__"
    )


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRule(
    BaseModel
):
    typename__: Literal["ReturnResponseRule"] = Field(alias="__typename")
    rule_id: str = Field(alias="ruleId")
    name: str
    priority: int
    response_strategy: "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleResponseStrategy" = Field(
        alias="responseStrategy"
    )
    status: "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleStatus"
    condition_set: "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSet" = Field(
        alias="conditionSet"
    )


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleResponseStrategy(
    BaseModel
):
    typename__: Literal[
        "ReturnResponseKeepItemStrategy",
        "ReturnResponseReturnItemStrategy",
        "ReturnResponseStrategy",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleStatus(
    BaseModel
):
    typename__: Literal[
        "ReturnRuleDisabledStatus", "ReturnRuleEnabledStatus", "SellerReturnRuleStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSet(
    BaseModel
):
    operator: ReturnRuleLogicalOperator
    conditions: list[
        Annotated[
            Union[
                "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnItemCategoryCondition",
                "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnItemLocationCountryCondition",
                "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnListingGroupCondition",
                "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnReasonCondition",
                "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnRefundRangeCondition",
                "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnShipmentOriginCountryCondition",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnItemCategoryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemCategoryCondition"] = Field(alias="__typename")
    categories: list[
        "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnItemCategoryConditionCategories"
    ]


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnItemCategoryConditionCategories(
    BaseModel
):
    category_id: str = Field(alias="categoryId")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnItemLocationCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemLocationCountryCondition"] = Field(
        alias="__typename"
    )
    item_location_countries: list[CountryAlpha2Code] = Field(
        alias="itemLocationCountries"
    )


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnListingGroupCondition(
    BaseModel
):
    typename__: Literal["ReturnListingGroupCondition"] = Field(alias="__typename")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnReasonCondition(
    BaseModel
):
    typename__: Literal["ReturnReasonCondition"] = Field(alias="__typename")
    return_reason_list: list[
        "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnReasonConditionReturnReasonList"
    ] = Field(alias="returnReasonList")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnReasonConditionReturnReasonList(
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


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnRefundRangeCondition(
    BaseModel
):
    typename__: Literal["ReturnRefundRangeCondition"] = Field(alias="__typename")
    min_refund_amount: "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount" = Field(
        alias="minRefundAmount"
    )
    max_refund_amount: Optional[
        "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount"
    ] = Field(alias="maxRefundAmount")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnShipmentOriginCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnShipmentOriginCountryCondition"] = Field(
        alias="__typename"
    )
    return_shipment_origin_countries: list[CountryAlpha2Code] = Field(
        alias="returnShipmentOriginCountries"
    )


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleInvalidConditionsError(
    BaseModel
):
    typename__: Literal["ReturnRuleInvalidConditionsError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    rule_condition_violation: list[
        "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleInvalidConditionsErrorRuleConditionViolation"
    ] = Field(alias="ruleConditionViolation")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleInvalidConditionsErrorRuleConditionViolation(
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


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleMissingConditionError(
    BaseModel
):
    typename__: Literal["ReturnRuleMissingConditionError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleNameError(
    BaseModel
):
    typename__: Literal["ReturnRuleNameError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    contains_invalid_characters: bool = Field(alias="containsInvalidCharacters")
    duplicate_rule_name: bool = Field(alias="duplicateRuleName")
    name_constraint: "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleNameErrorNameConstraint" = Field(
        alias="nameConstraint"
    )


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleNameErrorNameConstraint(
    BaseModel
):
    character_limit: "UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleNameErrorNameConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )
    allowed_pattern: str = Field(alias="allowedPattern")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleNameErrorNameConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


class UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnRuleNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_rule_id: str = Field(alias="requestedRuleId")


UpdateSellerReturnResponseRuleCondition.model_rebuild()
UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRule.model_rebuild()
UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSet.model_rebuild()
UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnItemCategoryCondition.model_rebuild()
UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnReasonCondition.model_rebuild()
UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnResponseRuleConditionSetConditionsReturnRefundRangeCondition.model_rebuild()
UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleInvalidConditionsError.model_rebuild()
UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleNameError.model_rebuild()
UpdateSellerReturnResponseRuleConditionUpdateSellerReturnResponseRuleConditionReturnRuleNameErrorNameConstraint.model_rebuild()
