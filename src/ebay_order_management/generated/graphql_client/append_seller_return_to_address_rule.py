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


class AppendSellerReturnToAddressRule(BaseModel):
    append_seller_return_to_address_rule: Union[
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleFeatureNotEnabledError",
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleInvalidConditionsError",
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleLimitExceededError",
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleMissingConditionError",
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleNameError",
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRequiredError",
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRule",
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressValidationError",
    ] = Field(alias="appendSellerReturnToAddressRule", discriminator="typename__")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleInvalidConditionsError(
    BaseModel
):
    typename__: Literal["ReturnRuleInvalidConditionsError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    rule_condition_violation: list[
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleInvalidConditionsErrorRuleConditionViolation"
    ] = Field(alias="ruleConditionViolation")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleInvalidConditionsErrorRuleConditionViolation(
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


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleLimitExceededError(
    BaseModel
):
    typename__: Literal["ReturnRuleLimitExceededError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    max_allowed: int = Field(alias="maxAllowed")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleMissingConditionError(
    BaseModel
):
    typename__: Literal["ReturnRuleMissingConditionError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleNameError(
    BaseModel
):
    typename__: Literal["ReturnRuleNameError"] = Field(alias="__typename")
    contains_invalid_characters: bool = Field(alias="containsInvalidCharacters")
    duplicate_rule_name: bool = Field(alias="duplicateRuleName")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    name_constraint: "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleNameErrorNameConstraint" = Field(
        alias="nameConstraint"
    )


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleNameErrorNameConstraint(
    BaseModel
):
    allowed_pattern: str = Field(alias="allowedPattern")
    character_limit: "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleNameErrorNameConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleNameErrorNameConstraintCharacterLimit(
    BaseModel
):
    max_length: int = Field(alias="maxLength")
    min_length: int = Field(alias="minLength")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRequiredError(
    BaseModel
):
    typename__: Literal["ReturnToAddressRequiredError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    address_routing_strategy: "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRequiredErrorAddressRoutingStrategy" = Field(
        alias="addressRoutingStrategy"
    )
    error_message: str = Field(alias="errorMessage")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRequiredErrorAddressRoutingStrategy(
    BaseModel
):
    typename__: Literal[
        "ReturnToAddressRoutingStrategy",
        "ReturnToNearestSellerAddressStrategy",
        "ReturnToOriginalShipFromAddressStrategy",
        "ReturnToSpecificAddressStrategy",
    ] = Field(alias="__typename")
    display_text: str = Field(alias="displayText")
    code: str


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRule(
    BaseModel
):
    typename__: Literal["ReturnToAddressRule"] = Field(alias="__typename")
    address_routing_strategy: "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleAddressRoutingStrategy" = Field(
        alias="addressRoutingStrategy"
    )
    condition_set: "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSet" = Field(
        alias="conditionSet"
    )
    name: str
    priority: int
    rule_id: str = Field(alias="ruleId")
    status: "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleStatus"


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleAddressRoutingStrategy(
    BaseModel
):
    typename__: Literal[
        "ReturnToAddressRoutingStrategy",
        "ReturnToNearestSellerAddressStrategy",
        "ReturnToOriginalShipFromAddressStrategy",
        "ReturnToSpecificAddressStrategy",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSet(
    BaseModel
):
    conditions: list[
        Annotated[
            Union[
                "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnItemCategoryCondition",
                "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnItemLocationCountryCondition",
                "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnListingGroupCondition",
                "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnReasonCondition",
                "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnRefundRangeCondition",
                "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnShipmentOriginCountryCondition",
            ],
            Field(discriminator="typename__"),
        ]
    ]
    operator: ReturnRuleLogicalOperator


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnItemCategoryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemCategoryCondition"] = Field(alias="__typename")
    categories: list[
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnItemCategoryConditionCategories"
    ]


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnItemCategoryConditionCategories(
    BaseModel
):
    id: str


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnItemLocationCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemLocationCountryCondition"] = Field(
        alias="__typename"
    )
    item_location_countries: list[CountryAlpha2Code] = Field(
        alias="itemLocationCountries"
    )


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnListingGroupCondition(
    BaseModel
):
    typename__: Literal["ReturnListingGroupCondition"] = Field(alias="__typename")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnReasonCondition(
    BaseModel
):
    typename__: Literal["ReturnReasonCondition"] = Field(alias="__typename")
    return_reason_list: list[
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnReasonConditionReturnReasonList"
    ] = Field(alias="returnReasonList")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnReasonConditionReturnReasonList(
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


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnRefundRangeCondition(
    BaseModel
):
    typename__: Literal["ReturnRefundRangeCondition"] = Field(alias="__typename")
    max_refund_amount: Optional[
        "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount"
    ] = Field(alias="maxRefundAmount")
    min_refund_amount: "AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount" = Field(
        alias="minRefundAmount"
    )


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnShipmentOriginCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnShipmentOriginCountryCondition"] = Field(
        alias="__typename"
    )
    return_shipment_origin_countries: list[CountryAlpha2Code] = Field(
        alias="returnShipmentOriginCountries"
    )


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleStatus(
    BaseModel
):
    typename__: Literal[
        "ReturnRuleDisabledStatus", "ReturnRuleEnabledStatus", "SellerReturnRuleStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressValidationError(
    BaseModel
):
    typename__: Literal["ReturnToAddressValidationError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    invalid_address_id: str = Field(alias="invalidAddressId")


AppendSellerReturnToAddressRule.model_rebuild()
AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleInvalidConditionsError.model_rebuild()
AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleNameError.model_rebuild()
AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnRuleNameErrorNameConstraint.model_rebuild()
AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRequiredError.model_rebuild()
AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRule.model_rebuild()
AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSet.model_rebuild()
AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnItemCategoryCondition.model_rebuild()
AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnReasonCondition.model_rebuild()
AppendSellerReturnToAddressRuleAppendSellerReturnToAddressRuleReturnToAddressRuleConditionSetConditionsReturnRefundRangeCondition.model_rebuild()
